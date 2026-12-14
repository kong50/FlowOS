# Changelog

格式参考 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/)，版本遵循 [SemVer](https://semver.org/lang/zh-CN/)。

## [0.4.1-ict] — 2026-12-08

面向 2026 华为 ICT 大赛 · 创新赛 · 赛题 1 的参赛发布。

### 新增
- `docs/COMPETITION.md`：参赛作品说明（背景与价值、创新性、数据与处理、代码解读、量化指标、演示脚本）
- `docs/HUAWEI_CLOUD.md`：CodeArts 代码智能体、AI 开发者空间、RDS、DCS、SWR、CCE、OBS 的接入与部署步骤
- `deploy/huawei/`：RDS 初始化 SQL、Dockerfile、CCE 部署清单、SWR 构建脚本、环境变量模板
- `scripts/huawei_env_check.py`：部署前配置自检（不联网、不打印密钥）
- `download/`：免安装可执行文件与 SHA256 校验值
- `docs/DEPENDENCIES.md`：三套形态的依赖矩阵（桌面 / 云上容器 / 技能包），锁定版本、华为云服务规格，明确「本仓库不需要 Node / Rust / huawei SDK」
- `docs/LICENSE-GUIDE.md`：开源许可证说明（MIT 中文释义、可做与不可做、开源边界、15 项第三方依赖许可证明细、商标与贡献授权）
- `docs/USER_GUIDE.md`：8 个界面小节各插入 1 张实机截图，补全分辨率与获取方式
- `docs/ARCHITECTURE.md`：新增「模块清单与开源边界」，按界面层 / 引擎层 / 生态层三张表标出开源状态
- README 新增「📚 文档导航」：赛规五份材料（源代码说明 / 依赖环境 / 部署指导 / 使用文档 / 许可证说明）逐项对上文件
- `docs/assets/screens/`：8 张 1920×1080 真实界面截图（Dashboard 概览、Skill Factory 三种创建模式、Flow Studio 画布与节点配置、Run Center 日志与进度、Skill Vault 版本历史、Artifact Vault 成果、Evolution Lab 优化建议、Connect Hub 模型配置），WebP 进 README，2560×1640 PNG 原图打包为 Release 附件
- `docs/huawei/codearts-log.md`：CodeArts 使用记录模板与证据清单

### 变更
- README 重写为参赛版本：评审维度对应表、华为云资源使用表、参赛材料清单
- 开源范围明确区分「生态层（MIT）」与「引擎（闭源，按组委会要求开放评审权限）」
- 技能包补齐 `metadata.author`；`citation-factcheck`、`knowledge-vault` 补写输入契约
- README / README_EN 截图区由 4 张换成 8 张带标题带的实机截图，覆盖 Dashboard、Skill Factory、Flow Studio、Run Center、Skill Vault、Artifact Vault、Evolution Lab、Connect Hub

### 修复
- 仓库行尾统一为 LF（`.gitattributes`），避免 Windows 下 CI 差异
- 移除 4 张未被引用、且会误导为真实截图的示意插图
- 安装说明中的文件名与实际产物统一为 `.exe`

### 发布准备
- `scripts/setup_repo.py`：一条命令替换 `kong50` / `kong50` / `users.noreply.github.com` / `OWNER` 共 11 处占位符，并自动复检残留
- `docs/PUBLISH.md` 重写：三十秒速览、内容放置对照表、认证与推失败的排错

## [0.4.1] — 2026-12-07

### 新增
- 14 个官方技能包，统一 front matter 与七段式正文结构
- 技能包规范 v1（`docs/SKILL_SPEC.md`），含节点类型、边规则、变量引用、安全边界
- `scripts/validate_skills.py` 与 CI 校验（S1–S8 规则）
- 桌面版一键启动（Windows x64），无需安装 Python / Node
- 成果物导出与运行回放

### 变更
- 欢迎页影像改为随滚动驱动播放，不再自动循环
- 浅色主题补齐浮层与能力列表的对比度覆盖，修掉白字压浅底
- 启动器改用系统浏览器内核的独立实例，避免与用户日常浏览器配置冲突

### 修复
- 修复启动器在无控制台环境下崩溃（标准流为 `None`）
- 修复残留实例导致新窗口连接到已关闭端口
- 修复文档解析正则的转义错误导致构建失败

### 已知问题
- Windows SmartScreen 会提示未知发布者（无代码签名）
- 图片 OCR 依赖本机 Tesseract，未安装时该能力不可用
- macOS / Linux 无构建

## [0.4.0] — 2026-12-07

### 新增
- 三种技能创建模式：自然语言、文档解析、成品逆向
- Flow Studio 条件分支与有界循环
- 审批节点：阻塞、通过、驳回带反馈
- 技能版本快照与恢复
- Evolution Lab 反馈采集与改进建议

### 变更
- 统一视觉语言：浮动胶囊导航、无边框浮层、光标视差
- 主题切换（Obsidian / Mist）

## [0.3.0] — 2026-12-06

### 新增
- Skill Vault 技能库与详情视图
- Run Center 执行监控与日志流
- Artifact Vault 成果物存储
- 本地 SQLite 持久化

## [0.2.0] — 2026-12-06

### 新增
- 首个可用版本：技能创建、单链执行、成果输出
- 本地 API 与前端联调打通
