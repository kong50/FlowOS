#!/usr/bin/env python3
"""华为云部署配置自检。

用法：
    python scripts/huawei_env_check.py            # 读取环境变量
    python scripts/huawei_env_check.py .env       # 读取指定 env 文件

只做静态检查（变量是否存在、连接串格式是否合法），不发起任何网络请求，
不会打印任何密钥明文。
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from urllib.parse import urlparse

REGIONS = {
    "cn-north-4", "cn-north-1", "cn-east-2", "cn-east-3",
    "cn-south-1", "cn-southwest-2", "cn-north-9", "ap-southeast-1",
}

REQUIRED_ANY = ("FLOWOS_DB_URL", "FLOWOS_REDIS_URL")

MYSQL_RE = re.compile(r"^mysql(\+\w+)?://(?P<user>[^:]+):(?P<pwd>[^@]*)@(?P<host>[^:/]+)(:(?P<port>\d+))?/(?P<db>[\w-]+)")
REDIS_RE = re.compile(r"^rediss?://(?::(?P<pwd>[^@]*)@)?(?P<host>[^:/]+)(:(?P<port>\d+))?/(?P<db>\d+)")


def load_env(path: Path | None) -> dict[str, str]:
    data = dict(os.environ)
    if path and path.is_file():
        for line in path.read_text(encoding="utf-8", errors="ignore").splitlines():
            line = line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            k, v = line.split("=", 1)
            data[k.strip()] = v.strip().strip('"').strip("'")
    return data


def mask(value: str) -> str:
    if not value:
        return "(空)"
    if len(value) <= 8:
        return "*" * len(value)
    return value[:4] + "*" * (len(value) - 8) + value[-4:]


def check(env: dict[str, str]) -> tuple[list[str], list[str]]:
    errors: list[str] = []
    warnings: list[str] = []

    db = env.get("FLOWOS_DB_URL", "")
    redis_url = env.get("FLOWOS_REDIS_URL", "")

    if not any(env.get(k) for k in REQUIRED_ANY):
        warnings.append(
            "既没有 FLOWOS_DB_URL 也没有 FLOWOS_REDIS_URL：将回退到本地 SQLite + 内存缓存，"
            "适合单机演示，但不满足「云上部署」要求"
        )

    if db:
        m = MYSQL_RE.match(db)
        if not m:
            errors.append("FLOWOS_DB_URL 格式非法，应为 mysql+pymysql://user:pwd@host:3306/db?charset=utf8mb4")
        else:
            host = m.group("host")
            if "myhuaweicloud.com" not in host:
                warnings.append(f"FLOWOS_DB_URL 的主机不像华为云 RDS 内网地址：{host}")
            if m.group("pwd") in ("", "CHANGE_ME"):
                errors.append("FLOWOS_DB_URL 仍是占位密码，请改成真实密码")
            if not m.group("db"):
                errors.append("FLOWOS_DB_URL 缺少数据库名")

    if redis_url:
        r = REDIS_RE.match(redis_url)
        if not r:
            errors.append("FLOWOS_REDIS_URL 格式非法，应为 redis://:pwd@host:6379/0")
        elif r.group("pwd") in ("", "CHANGE_ME"):
            errors.append("FLOWOS_REDIS_URL 仍是占位密码")
        elif "myhuaweicloud.com" not in r.group("host"):
            warnings.append("FLOWOS_REDIS_URL 的主机不像华为云 DCS 内网地址")

    model_url = env.get("FLOWOS_MODEL_BASE_URL", "")
    if model_url:
        p = urlparse(model_url)
        if p.scheme not in ("http", "https") or not p.netloc:
            errors.append("FLOWOS_MODEL_BASE_URL 不是合法 URL")
        if not env.get("FLOWOS_MODEL_API_KEY"):
            warnings.append("配置了模型端点但没有 FLOWOS_MODEL_API_KEY，AI 节点会返回本地兜底")
        if not env.get("FLOWOS_MODEL_NAME"):
            warnings.append("缺少 FLOWOS_MODEL_NAME，多数兼容端点需要显式模型名")
    else:
        warnings.append("未配置模型端点：AI 节点将使用明确标注的本地兜底结果")

    region = env.get("HUAWEI_REGION", "")
    if region and region not in REGIONS:
        warnings.append(f"HUAWEI_REGION 不在常见取值内：{region}（确认区域名拼写）")

    ak = env.get("HUAWEI_AK", "")
    sk = env.get("HUAWEI_SK", "")
    if ak or sk:
        if not (ak and sk):
            errors.append("HUAWEI_AK / HUAWEI_SK 必须成对出现")
        elif "CHANGE_ME" in ak or "CHANGE_ME" in sk:
            errors.append("HUAWEI_AK / HUAWEI_SK 仍是占位值")
        else:
            warnings.append(
                f"检测到华为云凭证 AK={mask(ak)}；请确认它们只在本地脚本使用，不进镜像、不进 Git"
            )

    return errors, warnings


def main(argv: list[str]) -> int:
    path = Path(argv[1]) if len(argv) > 1 else None
    env = load_env(path)
    errors, warnings = check(env)

    src = f"文件 {path}" if path else "环境变量"
    print(f"检查来源：{src}\n")

    for w in warnings:
        print(f"  warn  {w}")
    for e in errors:
        print(f"  ERROR {e}")

    print()
    if errors:
        print(f"{len(errors)} 个错误，{len(warnings)} 个提示。修复后再部署。")
        print("配置说明见 docs/HUAWEI_CLOUD.md 第 8 节。")
        return 1

    print(f"通过（{len(warnings)} 个提示）。")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
