# 华为云部署包

四个文件解决「怎么上云」，其余细节在 [docs/HUAWEI_CLOUD.md](../../docs/HUAWEI_CLOUD.md)。

| 文件 | 用途 |
|---|---|
| `Dockerfile` | API 镜像（非 root、健康检查、含共享技能库） |
| `requirements-cloud.txt` | 云上依赖（RDS/Redis 版本，与本地略有差异） |
| `rds-init.sql` | RDS for MySQL 建库建表 + 最小权限账号 |
| `cce-deployment.yaml` | CCE：ConfigMap + Deployment(3 副本) + Service + HPA |
| `docker-compose.huawei.yml` | 单机云主机形态（一容器 + 外部 RDS/Redis） |
| `build-and-push.sh` | 构建并推送镜像到 SWR |
| `.env.huawei.example` | 环境变量模板 |

## 最短路径（25 分钟）

```bash
# 1. 环境变量
cp .env.huawei.example .env
vi .env                    # 填 RDS / Redis / 模型端点

# 2. 数据库
mysql -h <rds-host> -u root -p < rds-init.sql

# 3. 镜像
bash build-and-push.sh     # 需完整源码包（含 services/）

# 4. 部署
kubectl create namespace flowos
kubectl -n flowos create secret generic flowos-secret \
  --from-literal=rds-url="${FLOWOS_DB_URL}" \
  --from-literal=redis-url="${FLOWOS_REDIS_URL}" \
  --from-literal=model-api-key="${FLOWOS_MODEL_API_KEY}"
kubectl apply -f cce-deployment.yaml

# 5. 验证
kubectl -n flowos get svc flowos-api
curl http://<EXTERNAL-IP>/api/health
```

## 注意

- **凭证不进镜像、不进 Git**：只走 Secret 与 `.env`（已 gitignore）
- **区域必须一致**：SWR、CCE、RDS、DCS 同一 region，否则跨区拉取失败或延迟高
- **演示结束先删 CCE**：它是唯一按节点计费且最贵的资源
- `build-and-push.sh` 会检查 `services/` 是否存在；公开仓库不含该目录，这是刻意的
