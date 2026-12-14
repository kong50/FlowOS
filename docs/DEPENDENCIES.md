# 依赖环境

三种使用形态，依赖完全不同。**先看你在用哪一种**，别把云上的依赖装到本机。

| 形态 | 你要准备什么 | 要不要装 Python / Node |
|---|---|---|
| 桌面版（exe） | 一个 Windows 目录 | 都不要 |
| 云上 API（CCE / 单机 Docker） | Docker、RDS、Redis、SWR | 不用，镜像里自带 |
| 只用技能包 | 一个能放长 system prompt 的模型 | 都不要（校验脚本除外） |

---

## 1. 桌面版运行环境

| 项目 | 最低 | 建议 |
|---|---|---|
| 系统 | Windows 10 1809（x64） | Windows 11 22H2+ |
| CPU | 2 核 | 4 核 |
| 内存 | 4 GB | 8 GB |
| 磁盘 | 500 MB | 2 GB（留给成果物与上传的源文件） |
| 运行时 | WebView2 Runtime（系统一般自带） | 保持自动更新 |
| 网络 | AI 节点需要 | 非 AI 节点可完全离线 |
| 显示 | 1280×720 | 1920×1080 |

- 单文件 exe 内含 Python 运行时与前端资源，**不需要**你预装 Python、Node、数据库。
- 数据落在 `%APPDATA%\FlowOS\`（SQLite + 源文件 + 日志），卸载即删，见 [INSTALL.md](INSTALL.md)。
- macOS / Linux 桌面版未提供，见 [ROADMAP](../ROADMAP.md)。

---

## 2. 云上 API 依赖（华为云 CCE / 单机 Docker）

### 2.1 镜像基底与系统包

| 项 | 值 | 说明 |
|---|---|---|
| 基础镜像 | `python:3.11-slim` | 见 [`deploy/huawei/Dockerfile`](../deploy/huawei/Dockerfile) |
| 系统包 | `curl`、`tzdata` | `curl` 用于 HEALTHCHECK；`tzdata` 保证日志时间为 Asia/Shanghai |
| 运行用户 | `flowos`（uid 10001，非 root） | 容器不以 root 跑 |
| 暴露端口 | 8000 | `/api/health` 为健康检查 |

### 2.2 Python 依赖

以 [`deploy/huawei/requirements-cloud.txt`](../deploy/huawei/requirements-cloud.txt) 为唯一准绳（全部锁定精确版本）：

| 依赖 | 版本 | 用途 |
|---|---|---|
| `fastapi` | 0.109.0 | HTTP 接口层 |
| `uvicorn[standard]` | 0.27.0 | ASGI 服务器 |
| `pydantic` | 2.5.3 | 请求/响应模型校验 |
| `python-multipart` | 0.0.6 | 文件上传（源文档解析） |
| `pyyaml` | 6.0.1 | 技能包 front matter 解析 |
| `pymysql` | 1.1.0 | 连 RDS for MySQL |
| `cryptography` | 42.0.5 | 密钥加密与 MySQL 认证插件 |
| `sqlalchemy` | 2.0.25 | ORM 与会话管理 |
| `redis` | 5.0.1 | 连 DCS for Redis（状态缓存、并发锁） |
| `pypdf` | 4.0.1 | PDF 源文档解析 |
| `python-docx` | 1.1.0 | DOCX 源文档解析 |
| `openpyxl` | 3.1.2 | XLSX 源文档解析 |
| `python-pptx` | 0.6.23 | PPTX 源文档解析 |
| `psutil` | 5.9.8 | 运行观测（内存、CPU） |
| `httpx` | 0.26.0 | 调用 OpenAI 兼容端点 |

> 文档解析四个库（pypdf / python-docx / openpyxl / python-pptx）是**可选能力**：去掉它们镜像会小一圈，但 `源文档 → 技能` 的逆向解析不可用。当前默认保留。

各依赖的许可证见 [LICENSE-GUIDE.md](LICENSE-GUIDE.md) 第五节。

### 2.3 部署工具链（在你自己机器上，不在镜像里）

| 工具 | 版本 | 用途 |
|---|---|---|
| Docker | 20.10+ | 构建镜像 |
| `hcloud`（KooCLI） | 最新 | 查 SWR 登录指令；也可只用 `docker login` |
| `kubectl` | 与 CCE 集群同版本 ±1 | 应用 `cce-deployment.yaml` |
| bash | 4+ | 跑 `build-and-push.sh` |

`scripts/huawei_env_check.py` 只依赖 Python 3.9+ 标准库，无第三方包。

### 2.4 华为云服务版本要求

| 服务 | 版本 / 规格 | 用途 |
|---|---|---|
| RDS for MySQL | MySQL 8.0，通用型 2 核 4 GB 起，存储 20 GB 起 | 技能、版本、运行记录、成果元数据 |
| DCS for Redis | Redis 6.0+，单机 256 MB 起 | 运行状态缓存、并发执行锁 |
| SWR | 组织 + 命名空间 | 镜像托管 |
| CCE | Kubernetes 1.25+ | 容器编排 |
| OBS | 标准存储 | 成果物归档（可选） |
| CodeArts | 代码智能体 + Pipeline | 开发期使用（必选资源） |

开通步骤、AK/SK 权限最小集见 [HUAWEI_CLOUD.md](HUAWEI_CLOUD.md)。

---

## 3. 技能包与校验脚本

技能包是纯 Markdown，**零运行时依赖**——贴进任何支持长 system prompt 的模型即可用。

想跑仓库自带的校验（14 个包结构、front matter、连线合法性）：

```bash
python scripts/validate_skills.py     # 需要 Python 3.9+，只用标准库
```

---

## 4. 模型端点

只依赖 **OpenAI 兼容协议**，不绑定厂商：

| 配置项 | 示例 | 说明 |
|---|---|---|
| Base URL | `https://api.openai.com/v1` | 华为云盘古、DeepSeek、vLLM、Ollama 均可 |
| API Key | `sk-...` | 桌面版本机加密存储；容器版走环境变量 |
| Model | `gpt-4o-mini` | 按端点实际支持的名字填 |
| 超时 | 60 s | 长文档解析调到 120 s+ |

容器版对应的环境变量：`FLOWOS_MODEL_BASE_URL` / `FLOWOS_MODEL_API_KEY` / `FLOWOS_MODEL_NAME`，模板见 [`deploy/huawei/.env.huawei.example`](../deploy/huawei/.env.huawei.example)。

不配端点也能跑：`ai` 节点返回**明确标注**的本地兜底结果，界面显示「已连接 / 未调用模型」，不会假装思考过。

---

## 5. 本仓库**不需要**的依赖

常被问到，一次说清：

| 依赖 | 为什么不需要 |
|---|---|
| Node.js 20 / npm 10 | 前端源码不在本仓库（见 [NOTICE.md](../NOTICE.md)），无需本地构建 |
| Rust 1.75 / Tauri CLI | 桌面壳源码不在本仓库，打 exe 用 Release 产物 |
| `huaweicloudsdk*` Python 包 | 部署走 Docker + `hcloud` CLI，不在运行时依赖里 |
| MySQL / Redis 本机安装 | 桌面版用 SQLite + 进程内缓存；云上版本连托管实例 |

看到别人的文档让你装这些，那是**有源码的版本**；本仓库是「生态层开源 + 引擎二进制」的形态，两者依赖清单不同。

---

## 6. 版本一致性

- 依赖升级只改 `requirements-cloud.txt`，并在 [CHANGELOG](../CHANGELOG.md) 记一行「为什么升」。
- 升级后必须重跑：`bash deploy/huawei/build-and-push.sh` + 容器 `/api/health` 探活 + 一次完整流程（技能 → 运行 → 成果）。
- 桌面版的依赖由发布者打包进 exe，使用者侧不可改，也不要改。
