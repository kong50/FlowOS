#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""检查仓库内 Markdown 的相对链接是否都能解析。

被 .github/workflows/validate-skills.yml 调用，也可以本地跑：

    python scripts/check_links.py

规则：
- 只校验相对链接；http(s) / mailto / 纯锚点跳过
- 以 `..` 开头的链接指向仓库外（releases / discussions / security），跳过
- 代码块与行内代码里的示例不参与校验
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP_PREFIXES = ("..", "/")
LINK_RE = re.compile(r"\[[^\]]*\]\((?!https?://|#|mailto:)([^)]+)\)")


def strip_code(text: str) -> str:
    text = re.sub(r"```.*?```", "", text, flags=re.S)
    return re.sub(r"`[^`]*`", "", text)


def main() -> int:
    bad: list[str] = []
    checked = 0
    for md in ROOT.rglob("*.md"):
        if ".git" in md.parts:
            continue
        text = strip_code(md.read_text(encoding="utf-8", errors="ignore"))
        for target in LINK_RE.findall(text):
            target = target.split("#")[0].strip()
            if not target or target.startswith(SKIP_PREFIXES):
                continue
            checked += 1
            if not (md.parent / target).exists():
                bad.append(f"{md.relative_to(ROOT).as_posix()} -> {target}")

    if bad:
        print(f"发现 {len(bad)} 个失效链接：")
        for line in bad:
            print("  " + line)
        return 1

    print(f"OK：校验 {checked} 个相对链接，全部可达")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
