#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""发布前一键替换占位符。

用法：
    python scripts/setup_repo.py --owner 你的GitHub用户名 --email 你的邮箱 [--name 显示名] [--domain 域名]

做的事情：
    1. 把 <owner> / <your-name> / OWNER 替换成你的 GitHub 用户名
    2. 把 <your-domain> 替换成邮箱域名（或 --domain 指定的值）
    3. 列出每个文件改了几处，改完提示下一步命令

默认只改文件，不碰 git。加 --commit 会顺手提交一次。
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
SKIP_DIRS = {".git", "node_modules", "download"}
# 本脚本自身与发布手册里出现占位符是「说明用途」，不参与替换
SKIP_FILES = {"scripts/setup_repo.py", "docs/PUBLISH.md"}
SUFFIXES = {".md", ".yml", ".yaml", ".json", ".py", ".sh", ".txt", ".cff"}

# 顺序有意义：<your-name> 必须先于 <owner> 处理，避免部分匹配
PLACEHOLDERS = ("<your-name>", "<owner>", "<your-domain>", "OWNER")


def iter_files() -> list[Path]:
    out = []
    for p in ROOT.rglob("*"):
        if not p.is_file():
            continue
        if any(part in SKIP_DIRS for part in p.relative_to(ROOT).parts):
            continue
        if p.relative_to(ROOT).as_posix() in SKIP_FILES:
            continue
        if p.suffix.lower() not in SUFFIXES:
            continue
        out.append(p)
    return sorted(out)


def build_mapping(owner: str, name: str, domain: str) -> dict[str, str]:
    return {
        "<your-name>": name,
        "<owner>": owner,
        "<your-domain>": domain,
    }


def main() -> int:
    ap = argparse.ArgumentParser(description="替换发布占位符")
    ap.add_argument("--owner", required=True, help="GitHub 用户名，例如 zhangsan")
    ap.add_argument("--email", help="你的邮箱，用于推导域名与 git 身份")
    ap.add_argument("--name", help="提交显示名，默认同 --owner")
    ap.add_argument("--domain", help="举报/安全邮箱域名，默认取邮箱的 @ 后半段")
    ap.add_argument("--commit", action="store_true", help="改完自动 git commit")
    args = ap.parse_args()

    owner = args.owner.strip().lstrip("@")
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9-]{0,38})", owner):
        print(f"× GitHub 用户名不合法：{owner}")
        print("  只能包含字母、数字、连字符，且以字母或数字开头，最长 39 位。")
        return 2

    name = (args.name or owner).strip()
    domain = (args.domain or "").strip()
    if not domain:
        if args.email and "@" in args.email:
            domain = args.email.split("@", 1)[1].strip()
        else:
            domain = "example.com"

    mapping = build_mapping(owner, name, domain)
    total = 0
    touched = 0

    print(f"用户名 : {owner}")
    print(f"显示名 : {name}")
    print(f"域名   : {domain}")
    print("-" * 56)

    for path in iter_files():
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        original = text
        hits: list[str] = []

        for key in PLACEHOLDERS:
            if key == "OWNER":
                # 只替换 github.com/OWNER/ 这种 URL 里的 OWNER，不误伤普通单词
                pattern = re.compile(r"github\.com/OWNER/")
                count = len(pattern.findall(text))
                if count:
                    text = pattern.sub(f"github.com/{owner}/", text)
                    hits.append(f"OWNER×{count}")
                continue

            count = text.count(key)
            if count:
                text = text.replace(key, mapping[key])
                hits.append(f"{key}×{count}")

        if text != original:
            path.write_text(text, encoding="utf-8")
            rel = path.relative_to(ROOT).as_posix()
            print(f"  改  {rel:52s} {', '.join(hits)}")
            n = sum(int(h.split("×")[1]) for h in hits)
            total += n
            touched += 1

    print("-" * 56)
    if total == 0:
        print("没有发现占位符——可能已经替换过了。")
    else:
        print(f"共替换 {total} 处，涉及 {touched} 个文件。")

    leftovers = []
    for path in iter_files():
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for key in ("<owner>", "<your-name>", "<your-domain>", "github.com/OWNER/"):
            if key in text:
                leftovers.append(f"{path.relative_to(ROOT).as_posix()} -> {key}")
    if leftovers:
        print("\n仍有残留：")
        for line in leftovers:
            print("  " + line)
    elif total:
        print("复检通过：没有残留占位符。")

    if total and args.commit:
        if args.email:
            subprocess.run(["git", "config", "user.name", name], cwd=ROOT, check=False)
            subprocess.run(["git", "config", "user.email", args.email], cwd=ROOT, check=False)
        subprocess.run(["git", "add", "-A"], cwd=ROOT, check=False)
        subprocess.run(
            ["git", "commit", "-q", "-m", f"chore: 填入仓库所有者信息（{owner}）"],
            cwd=ROOT,
            check=False,
        )
        print("\n已提交。")

    print("\n下一步：")
    print(f'  git remote add origin https://github.com/{owner}/FlowOS.git')
    print("  git push -u origin main")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
