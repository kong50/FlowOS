#!/usr/bin/env python3
"""Validate FlowOS skill packs against SKILL_SPEC v1.

No third-party dependencies. Run from the repository root:

    python scripts/validate_skills.py              # validate skills/
    python scripts/validate_skills.py path/to/dir  # validate a specific directory

Exit code 0 = all packs pass (warnings allowed), 1 = at least one error.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

NAME_RE = re.compile(r"^[a-z][a-z0-9-]{1,38}[a-z0-9]$")
MAX_BYTES = 200 * 1024
MAX_DESC = 200
# Each required block accepts the aliases actually used by the official packs,
# so English and Chinese packs are equally valid.
REQUIRED_SECTIONS: dict[str, tuple[str, ...]] = {
    "输入": ("输入", "inputs", "input", "上下文"),
    "输出": ("输出", "交付物", "deliverables", "output", "outputs"),
    "质量红线": ("质量红线", "quality gates", "quality gate", "guardrails",
                 "safety boundaries", "安全边界", "质量门禁"),
}
FORBIDDEN = ("<script", "javascript:", "data:text/html")
CATEGORIES = {
    "engineering", "product", "research", "market", "analysis",
    "finance", "sales", "people", "growth", "knowledge", "academic",
}
BAD_DESC_PREFIX = ("帮助", "用于", "help", "helps", "used to")


def parse_front_matter(text: str) -> dict[str, str]:
    """Minimal YAML front-matter reader: flat `key: value` pairs plus
    `metadata:` sub-keys flattened as `metadata.key`."""
    if not text.startswith("---"):
        return {}
    end = text.find("\n---", 3)
    if end == -1:
        return {}
    block = text[3:end].strip("\n")

    data: dict[str, str] = {}
    current_ns: str | None = None
    for raw in block.splitlines():
        if not raw.strip() or raw.lstrip().startswith("#"):
            continue
        if raw[:1] not in (" ", "\t") and ":" in raw:
            key, _, value = raw.partition(":")
            key, value = key.strip(), value.strip()
            if value == "":
                current_ns = key
                continue
            current_ns = None
            data[key] = value.strip('"').strip("'")
        elif current_ns and ":" in raw:
            key, _, value = raw.strip().partition(":")
            data[f"{current_ns}.{key.strip()}"] = value.strip().strip('"').strip("'")
    return data


def heading_texts(text: str) -> list[str]:
    return [line.lstrip("#").strip() for line in text.splitlines() if line.startswith("#")]


def validate(pack_dir: Path) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []
    skill_file = pack_dir / "SKILL.md"

    # S3 directory naming
    if not NAME_RE.match(pack_dir.name):
        errors.append(f"S3 目录名不合规：{pack_dir.name}（应为小写连字符，2–40 字符）")

    if not skill_file.is_file():
        errors.append("S1 缺少 SKILL.md")
        return errors, warnings

    raw = skill_file.read_bytes()
    # S6 size
    if len(raw) > MAX_BYTES:
        errors.append(f"S6 文件过大：{len(raw) / 1024:.0f} KB > 200 KB")

    text = raw.decode("utf-8", errors="replace")
    meta = parse_front_matter(text)

    # S1 front matter parseable
    if not meta:
        errors.append("S1 front matter 缺失或无法解析（文件必须以 --- 开头）")
        return errors, warnings

    # S2 required fields
    name = meta.get("name", "")
    desc = meta.get("description", "")
    if not name:
        errors.append("S2 缺少 name")
    elif not 2 <= len(name) <= 60:
        errors.append(f"S2 name 长度不合规：{len(name)}（2–60）")

    if not desc:
        errors.append("S2 缺少 description")
    elif len(desc) > MAX_DESC:
        errors.append(f"S2 description 超长：{len(desc)} > {MAX_DESC}")
    elif desc.lower().startswith(BAD_DESC_PREFIX):
        warnings.append("S7 description 以「帮助/用于」开头，建议改成「谁 + 干什么 + 产出什么」")

    category = meta.get("category", "")
    if category and category not in CATEGORIES:
        warnings.append(f"category 不在建议枚举内：{category}")

    # S8 author
    if not meta.get("metadata.author"):
        warnings.append("S8 建议填写 metadata.author（GitHub handle）")

    # S4 body sections
    heads = [h.lower() for h in heading_texts(text)]
    for section, aliases in REQUIRED_SECTIONS.items():
        if not any(any(a.lower() in h for a in aliases) for h in heads):
            errors.append(f"S4 缺少小节：{section}（可用别名：{'/'.join(aliases)}）")

    # S5 forbidden payloads
    lowered = text.lower()
    for token in FORBIDDEN:
        if token in lowered:
            errors.append(f"S5 含禁止内容：{token}")

    return errors, warnings


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path("skills")
    if not root.is_dir():
        print(f"× 目录不存在：{root}")
        return 1

    packs = sorted(p for p in root.iterdir() if p.is_dir())
    if not packs:
        print(f"× {root} 下没有技能包")
        return 1

    total_errors = 0
    for pack in packs:
        errors, warnings = validate(pack)
        total_errors += len(errors)
        if errors:
            print(f"× {pack.name}")
            for e in errors:
                print(f"    error  {e}")
            for w in warnings:
                print(f"    warn   {w}")
        elif warnings:
            print(f"! {pack.name}")
            for w in warnings:
                print(f"    warn   {w}")
        else:
            print(f"✓ {pack.name}")

    print()
    print(f"{len(packs)} 个技能包，{total_errors} 个错误。")
    if total_errors:
        print("规范见 docs/SKILL_SPEC.md")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
