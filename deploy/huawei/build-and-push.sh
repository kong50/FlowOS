#!/usr/bin/env bash
# 构建并推送 FlowOS API 镜像到华为云 SWR
#
#   cd deploy/huawei
#   cp .env.huawei.example .env   # 填 AK/SK、SWR 组织、区域
#   bash build-and-push.sh
#
# 依赖：docker、curl、bash 4+

set -euo pipefail

cd "$(dirname "$0")"

if [[ ! -f .env ]]; then
  echo "缺少 .env：先执行 cp .env.huawei.example .env 并填写" >&2
  exit 1
fi

# shellcheck disable=SC1091
set -a; source .env; set +a

: "${SWR_ORG:?缺少 SWR_ORG}"
: "${SWR_REGION:?缺少 SWR_REGION}"
: "${IMAGE_TAG:=0.4.1}"

SWR_HOST="swr.${SWR_REGION}.myhuaweicloud.com"
IMAGE="${SWR_HOST}/${SWR_ORG}/flowos-api:${IMAGE_TAG}"

# 构建上下文需要私有 services/ 目录（闭源引擎），本仓库不含
if [[ ! -d "../../services" ]]; then
  echo "构建上下文缺少 services/（核心引擎不在公开仓库）。" >&2
  echo "请把完整源码包解压到仓库根目录后再执行，或直接使用 Release 中的镜像。" >&2
  exit 2
fi

echo "==> 构建镜像 ${IMAGE}"
docker build -f Dockerfile -t "flowos-api:${IMAGE_TAG}" ../..
docker tag "flowos-api:${IMAGE_TAG}" "${IMAGE}"

echo "==> 获取 SWR 临时登录指令"
if [[ -n "${SWR_LOGIN_CMD:-}" ]]; then
  # 控制台 → 容器镜像服务 → 登录指令，整段粘贴到 .env 的 SWR_LOGIN_CMD
  eval "${SWR_LOGIN_CMD}"
else
  echo "未提供 SWR_LOGIN_CMD，尝试使用 docker login 交互登录" >&2
  docker login "${SWR_HOST}"
fi

echo "==> 推送"
docker push "${IMAGE}"

echo
echo "完成：${IMAGE}"
echo "下一步：修改 cce-deployment.yaml 中的 image 后执行 kubectl apply -f cce-deployment.yaml"
