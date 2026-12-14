# FlowOS API 容器镜像（华为云 CCE 部署用）
#
# 构建上下文要求：仓库根目录，且包含完整源码目录 services/（引擎为闭源部分，
# 由评审包/私有仓库提供；本仓库提供 skills/ 与 docs/ 作为共享技能库与文档）。
#
#   docker build -f deploy/huawei/Dockerfile -t flowos-api:0.4.1 .

FROM python:3.11-slim AS base

ENV PYTHONUNBUFFERED=1 \
    PYTHONDONTWRITEBYTECODE=1 \
    PIP_NO_CACHE_DIR=1 \
    TZ=Asia/Shanghai

WORKDIR /app

RUN apt-get update \
 && apt-get install -y --no-install-recommends curl tzdata \
 && rm -rf /var/lib/apt/lists/*

COPY deploy/huawei/requirements-cloud.txt /app/requirements.txt
RUN pip install -r /app/requirements.txt

# 运行时源码（闭源部分，不进公开仓库）
COPY services /app/services

# 共享技能库与文档（公开部分）
COPY skills /app/skills
COPY docs /app/docs

# 以非 root 运行
RUN useradd -m -u 10001 flowos \
 && mkdir -p /data \
 && chown -R flowos:flowos /app /data
USER flowos

ENV FLOWOS_DATA_DIR=/data \
    FLOWOS_HEADLESS=1 \
    PORT=8000

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=3s --start-period=20s --retries=3 \
  CMD curl -fsS http://127.0.0.1:8000/api/health || exit 1

CMD ["python", "-m", "uvicorn", "services.api.main:app", "--host", "0.0.0.0", "--port", "8000"]
