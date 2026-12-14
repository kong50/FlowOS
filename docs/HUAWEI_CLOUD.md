# 华为云资源接入与部署

本文把「用了哪些华为云资源、怎么开、怎么配、怎么验」写成可执行步骤。
所有命令基于 `hcloud` CLI 与 `kubectl`，控制台路径同时给出。

前置：华为云账号已实名，已加入 ICT 大赛（大赛代金券与资源包在此账号下发放）。

---

## 0. 资源清单与费用

| 资源 | 规格建议 | 用途 | 预估（按需，未计代金券） |
|---|---|---|---|
| CodeArts 代码智能体 | 免费版 | 开发辅助（必选） | ￥0 |
| AI 开发者空间 | 免费额度 | 云端 IDE | ￥0 |
| RDS for MySQL 8.0 | 单机 2 核 4 GB / 40 GB | 技能库、运行记录 | 约 ￥0.6/小时 |
| DCS for Redis 6.0 | 单机 256 MB | 状态缓存、执行锁 | 约 ￥0.2/小时 |
| SWR 组织 | 默认 | 镜像托管 | 小容量免费 |
| CCE Turbo 集群 | 3 节点 × 2 核 4 GB | 云上部署 | 约 ￥3/小时 |
| OBS 标准存储 | 按量 | 成果物归档 | ￥0.1/GB/月 |

> 演示用最短路径：**只开 RDS（可选）+ 用本机 exe 演示**，云上部分用 25 分钟走一遍 CCE。
> 不为演示长期开 CCE，跑完即删。

---

## 1. CodeArts 代码智能体（必选）

### 1.1 获取

1. 打开 <https://developer.huaweicloud.com/codeartso.html>
2. 用参赛账号登录 → 下载 IDE 插件 / 桌面端
3. 首次使用按提示完成组织创建与权限授权

### 1.2 在项目中怎么用

本项目真实用到的四类任务（记录模板见 [huawei/codearts-log.md](huawei/codearts-log.md)）：

| 任务 | 提问方式 | 产出 |
|---|---|---|
| 需求收敛 | 贴赛题原文 + 用户访谈，要求输出「功能 / 非目标 / 验收标准」 | 三张清单，用于砍需求 |
| 代码生成 | 「按以下 Skill 规范生成一个 FastAPI 路由骨架，字段如下…」 | 路由与模型样板 |
| 构建修复 | 贴 PyInstaller 报错栈 | `--collect-submodules` 缺失的 hiddenimports |
| 缺陷定位 | 贴崩溃日志 + 相关代码 | 空 `sys.stderr` 的空值判断 |

### 1.3 评审要看什么

评审关注的是「你用智能体解决了什么问题」，不是「你打开了它」。所以每条记录都要有：
**问题 → 提问 → 智能体给的建议 → 你实际改了什么 → 结果**。缺最后一列等于没做。

---

## 2. AI 开发者空间

1. 打开 <https://devstation.developer.huaweicloud.com/aidevspace/>
2. 创建工作空间（规格选最小可用即可）
3. 在空间内 `git clone` 本仓库，安装依赖后可直接改技能包并跑校验：

```bash
git clone https://github.com/kong50/FlowOS.git
cd FlowOS
python scripts/validate_skills.py
```

用途：把「改技能包 → 校验 → 提交 PR」变成不依赖本机环境的流程。

---

## 3. RDS for MySQL

### 3.1 创建实例

控制台：数据库 → 云数据库 RDS → 购买实例 → MySQL 8.0 → 单机 → 2 核 4 GB → 40 GB。
网络选与后续 CCE 相同的 VPC / 子网。

CLI 方式（`hcloud` 已配置 AK/SK 时）：

```bash
hcloud RDS CreateInstance \
  --name flowos-mysql \
  --datastore.type MySQL --datastore.version 8.0 \
  --flavor rds.mysql.n1.large.2 \
  --volume.type CLOUDSSD --volume.size 40 \
  --region cn-north-4 --availability_zone cn-north-4a \
  --vpc_id <vpc-id> --subnet_id <subnet-id> \
  --security_group_id <sg-id> \
  --password '<强密码>'
```

### 3.2 初始化表结构

```bash
mysql -h <rds-host> -P 3306 -u root -p < deploy/huawei/rds-init.sql
```

表结构见 [`deploy/huawei/rds-init.sql`](../deploy/huawei/rds-init.sql)：技能、版本、运行、日志、成果、设置。

### 3.3 连接串

```text
mysql+pymysql://flowos:<password>@<rds-host>:3306/flowos?charset=utf8mb4
```

写入 `.env` 的 `FLOWOS_DB_URL`，不要写进代码或镜像。

> 安全组必须放通 CCE 节点网段（或 0.0.0.0/0 仅限演示期，演示结束立即收回）。

---

## 4. DCS for Redis

控制台：数据库 → 分布式缓存服务 DCS → 购买 → Redis 6.0 → 单机 256 MB。

```bash
hcloud DCS CreateInstance \
  --name flowos-redis --engine Redis --engine_version 6.0 \
  --capacity 0.25 --vpc_id <vpc-id> --subnet_id <subnet-id> \
  --security_group_id <sg-id> --password '<强密码>' \
  --region cn-north-4
```

连接串：`redis://:<password>@<dcs-host>:6379/0`

用途：

| Key | 用途 | TTL |
|---|---|---|
| `run:{id}:status` | 运行状态缓存 | 1 小时 |
| `lock:skill:{id}` | 防止同一技能并发执行 | 30 秒 |

---

## 5. 镜像构建与 SWR

```bash
# 1. 登录 SWR（区域要与 CCE 一致）
docker login -u cn-north-4@<AK> -p <token> swr.cn-north-4.myhuaweicloud.com

# 2. 构建（在仓库根目录）
docker build -f deploy/huawei/Dockerfile -t flowos-api:0.4.1 .

# 3. 打标签并推送
docker tag flowos-api:0.4.1 swr.cn-north-4.myhuaweicloud.com/flowos/flowos-api:0.4.1
docker push swr.cn-north-4.myhuaweicloud.com/flowos/flowos-api:0.4.1
```

或直接跑脚本：

```bash
cd deploy/huawei
cp .env.huawei.example .env && vi .env      # 填 AK/SK/组织名/区域
bash build-and-push.sh
```

> SWR 的长期登录凭证用「临时登录指令」，不要用永久 AK/SK 写进脚本。

---

## 6. CCE 部署

### 6.1 建集群

控制台：云容器引擎 CCE → 购买集群 → Turbo → 3 节点（2 核 4 GB）→ 网络与 RDS 同 VPC。

### 6.2 建 Secret（凭证只走 Secret）

```bash
kubectl create namespace flowos

kubectl -n flowos create secret generic flowos-secret \
  --from-literal=rds-url='mysql+pymysql://flowos:<pwd>@<rds-host>:3306/flowos?charset=utf8mb4' \
  --from-literal=redis-url='redis://:<pwd>@<dcs-host>:6379/0' \
  --from-literal=model-api-key='<模型端点密钥>'
```

### 6.3 部署

```bash
kubectl apply -f deploy/huawei/cce-deployment.yaml
kubectl -n flowos get pods -w
kubectl -n flowos get svc flowos-api
```

`cce-deployment.yaml` 内含：Deployment（3 副本、健康检查、资源限制）+ Service（LoadBalancer）+ HPA 说明。

### 6.4 验证

```bash
curl http://<loadbalancer-ip>/api/health
# {"status":"ok","service":"FlowOS API","time":"..."}
```

若返回 502：先看 Pod 是否 Ready（`kubectl -n flowos describe pod`），再看 RDS 安全组。

---

## 7. OBS 成果归档（可选）

```bash
obsutil mb obs://flowos-artifacts-<账号id>
obsutil cp ./artifacts/ obs://flowos-artifacts-<账号id>/2026-12/ -r
```

用途：把成果物按月份归档，生成带有效期的分享链接给客户或评审。

---

## 8. 环境变量总表

见 [`deploy/huawei/.env.huawei.example`](../deploy/huawei/.env.huawei.example)。

| 变量 | 必填 | 说明 |
|---|---|---|
| `FLOWOS_DB_URL` | 接 RDS 时必填 | MySQL 连接串；不填则用本地 SQLite |
| `FLOWOS_REDIS_URL` | 否 | 不填则用内存缓存 |
| `FLOWOS_MODEL_BASE_URL` | 否 | OpenAI 兼容端点（含盘古） |
| `FLOWOS_MODEL_API_KEY` | 否 | 模型密钥 |
| `FLOWOS_MODEL_NAME` | 否 | 模型名 |
| `HUAWEI_AK` / `HUAWEI_SK` | 否 | 仅本地部署脚本使用，**不要**进镜像 |
| `HUAWEI_REGION` | 否 | 默认 `cn-north-4` |
| `FLOWOS_DATA_DIR` | 否 | 本地数据目录，默认 `%APPDATA%\FlowOS` |

自检：

```bash
python scripts/huawei_env_check.py
```

会检查变量是否齐全、连接串格式是否合法、区域是否在大赛支持范围内，并打印缺失项的修复命令。

---

## 9. 常见问题

| 现象 | 原因 | 处理 |
|---|---|---|
| Pod `CrashLoopBackOff` | 连不上 RDS | 检查安全组、子网、密码特殊字符需 URL 编码 |
| `/api/health` 502 | Service 未选中 Pod | `kubectl -n flowos get endpoints` 看是否为空 |
| 镜像拉取失败 | SWR 与 CCE 不在同一区域 | 区域必须一致，或配置镜像拉取密钥 |
| RDS 连接超时 | 未放通节点网段 | 安全组入方向加节点 CIDR |
| 中文乱码 | 库字符集不是 utf8mb4 | 建库时指定 `CHARACTER SET utf8mb4` |
| 模型 401 | 密钥错或端点不兼容 | 先在 Connect Hub 里点「测试连接」 |

---

## 10. 演示结束的清理清单

- [ ] 删除 CCE 集群（最贵）
- [ ] 删除 RDS 实例（先备份）
- [ ] 删除 DCS 实例
- [ ] 收回安全组 0.0.0.0/0 规则
- [ ] 清理 SWR 无用镜像
- [ ] 解绑临时 AK/SK
