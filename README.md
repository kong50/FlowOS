<p align="center">
  <img src="docs/assets/banner.svg" alt="FlowOS — 个人 AI 工作流操作系统" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2ea44f?style=flat-square" alt="License"></a>
  <img src="https://img.shields.io/badge/version-0.4.1-1f6feb?style=flat-square" alt="Version">
  <img src="https://img.shields.io/badge/华为云-CodeArts%20%C2%B7%20RDS%20%C2%B7%20DCS%20%C2%B7%20CCE-c7373d?style=flat-square" alt="Huawei Cloud">
  <img src="https://img.shields.io/badge/skills-14-8957e5?style=flat-square" alt="Skills">
  <img src="https://img.shields.io/badge/PRs-welcome-brightgreen?style=flat-square" alt="PRs welcome">
</p>

<p align="center">
  <b>把「我怎么干的」变成「它能替我干的」。</b><br>
  <sub>自然语言 / 一份文档 / 一个成功案例 → 可测试、可版本化、可复用的 AI 工作流</sub>
</p>

<p align="center">
  <code>2026 华为 ICT 大赛 · 创新赛 · 赛题 1：基于华为云产品打造 AI 创新应用</code>
</p>

<p align="center">
  <a href="#-产品界面">产品界面</a> ·
  <a href="#-华为云资源使用">华为云</a> ·
  <a href="#-30-秒上手">快速开始</a> ·
  <a href="#-技能包">技能包</a> ·
  <a href="docs/COMPETITION.md">参赛材料</a> ·
  <a href="docs/SKILL_SPEC.md">规范</a> ·
  <a href="CONTRIBUTING.md">参与贡献</a> ·
  <a href="README_EN.md">English</a>
</p>

---

## 这是什么

大多数人和 AI 的协作方式，是每天重新解释一遍自己是谁、要什么、按什么标准交付。

FlowOS 换了个思路：**把你做过一次的成功交付，沉淀成一个 Skill。**

一个 Skill = 一段可读的说明（给模型看） + 一张有向无环图（给引擎跑） + 一份版本历史（给未来的你）。

| 你现在的状态 | FlowOS 想要的状态 |
|---|---|
| 每次都要重写一遍 prompt | 一次沉淀，反复调用 |
| 好用的 prompt 散落在聊天记录里 | 存在数据库，可检索、可版本化 |
| 复杂任务靠一条超长 prompt 硬撑 | 拆成节点，条件分支、循环、人工审批各归其位 |
| 换个模型就得好几天重调 | 节点与模型解耦，换端点不改工作流 |
| 团队里只有你会用 | 技能包是 Markdown，能被别人读懂、复用、改 |

> **一句话**：它不生产内容，它生产「能稳定生产内容的东西」。

---

## 📸 产品界面

<table>
  <tr>
    <td width="50%"><img src="docs/assets/screens/01-dashboard.webp" alt="Dashboard 概览"></td>
    <td width="50%"><img src="docs/assets/screens/02-skill-factory.webp" alt="Skill Factory 三种创建模式"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>01 Dashboard 概览</b>：一句话输入框，23 个技能、15 份成果一屏可见</sub></td>
    <td align="center"><sub><b>02 Skill Factory 三种创建模式</b>：灵感造流 / 知行转流 / 逆向造流</sub></td>
  </tr>
  <tr>
    <td><img src="docs/assets/screens/03-flow-studio.webp" alt="Flow Studio 画布与节点配置"></td>
    <td><img src="docs/assets/screens/04-run-center.webp" alt="Run Center 日志与进度"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>03 Flow Studio 画布与节点配置</b>：节点拖拽连线，右侧配执行指令与人工审批</sub></td>
    <td align="center"><sub><b>04 Run Center 日志与进度</b>：每步耗时、状态与归档结论全部可查</sub></td>
  </tr>
  <tr>
    <td><img src="docs/assets/screens/05-skill-vault.webp" alt="Skill Vault 版本历史"></td>
    <td><img src="docs/assets/screens/06-artifact-vault.webp" alt="Artifact Vault 成果"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>05 Skill Vault 版本历史</b>：工作流结构 + 版本记录，可回滚到任一版</sub></td>
    <td align="center"><sub><b>06 Artifact Vault 成果</b>：15 份成果卡，支持筛选与多格式导出</sub></td>
  </tr>
  <tr>
    <td><img src="docs/assets/screens/07-evolution-lab.webp" alt="Evolution Lab 优化建议"></td>
    <td><img src="docs/assets/screens/08-connect-hub.webp" alt="Connect Hub 模型配置"></td>
  </tr>
  <tr>
    <td align="center"><sub><b>07 Evolution Lab 优化建议</b>：反馈 → 提案 → 采纳，技能靠使用自我进化</sub></td>
    <td align="center"><sub><b>08 Connect Hub 模型配置</b>：API Base / 模型 ID / 密钥（已脱敏）+ 应用连接器</sub></td>
  </tr>
</table>

> 8 张截图均取自 v0.4.1 桌面版真实运行界面（1920×1080，深色 Obsidian 主题），未做视觉修饰，仅在图片下方加了标题带。全分辨率 PNG 原图（2560×1640）打包在 [Release v0.4.1](https://github.com/kong50/FlowOS/releases/tag/v0.4.1) 的 `FlowOS-screens-2560.zip` 附件里，可直接用于 PPT 与作品提交材料。

### 🎬 演示视频

<a href="docs/assets/demo/flowos-demo.mp4"><img src="docs/assets/demo/flowos-demo-poster.jpg" alt="FlowOS 实机演示" width="80%"></a>

> 5 分 28 秒实机录屏：从一句话发起任务、执行中人工审批，到成果沉淀进成果库的完整链路。文件在 [`docs/assets/demo/flowos-demo.mp4`](docs/assets/demo/flowos-demo.mp4)（16 MB）；GitHub 不内联预览这个体积的视频，进入页面点 **View raw** 即可下载播放，或 clone 后本地打开。


---

## 🏆 参赛信息

| 项目 | 内容 |
|---|---|
| 赛事 | 2026 华为 ICT 大赛 · 创新赛 |
| 赛题 | 赛题 1：基于华为云产品打造 AI 创新应用 |
| 应用领域 | 办公助手 / 行业应用（个人生产力与知识工作） |
| 必选资源 | 华为云 CodeArts 代码智能体 |
| 云服务 | RDS for MySQL、DCS for Redis、SWR + CCE（云上部署）、OBS（成果备份） |
| 展示形式 | Windows 桌面端可视化 Demo + 云上部署清单 + 免安装启动包 |
| 开源地址 | GitHub（本仓库） / Gitee 镜像 |
| 参赛材料 | [docs/COMPETITION.md](docs/COMPETITION.md)（作品说明、创新点、指标、代码解读） |

### 评审维度对应

| 评审维度 | 权重 | 本作品的回答 | 详见 |
|---|---|---|---|
| 创新性：场景创新 | 60% | 把「一次性对话」变成「可版本化的个人能力资产」，从「让 AI 回答」转为「让 AI 复现我最好的那次交付」 | [创新点](docs/COMPETITION.md) |
| 创新性：差异化 | 60% | 与工作流平台（重集成）、对话框（重单次）都不同：以 **Skill 包 + 人工审批节点 + 版本快照** 为最小单位 | [差异化对比](docs/COMPETITION.md) |
| 应用价值：真实需求 | 40% | 面向重复性知识工作（周报、面试评估、竞品调研、架构评审），单次节省 30–40 分钟 | [量化指标](docs/COMPETITION.md) |
| 应用价值：可复制 | 40% | 技能包是纯 Markdown，跨模型可用；14 个官方包开源可改 | [技能规范](docs/SKILL_SPEC.md) |
| 应用价值：架构完备 | 40% | 本地优先 + 云上可部署；引擎有明确安全边界（无任意代码执行） | [架构](docs/ARCHITECTURE.md) |

---

## ☁️ 华为云资源使用

本作品对华为云资源的使用分为「已接入」与「已就绪」两类，**不做模糊表述**——评委会问细节，含糊是最贵的失分方式。

| 华为云资源 | 用途 | 状态 | 入口 |
|---|---|---|---|
| **CodeArts 代码智能体** | 需求理解、Skill 模板生成、缺陷修复、测试用例生成 | ✅ 已使用（提示词记录见 [codearts-log](docs/huawei/codearts-log.md)） | [官方入口](https://developer.huaweicloud.com/codeartso.html) |
| **AI 开发者空间** | 云端开发与联调环境 | ✅ 已使用 | [入口](https://devstation.developer.huaweicloud.com/aidevspace/) |
| **RDS for MySQL** | 云端技能库与运行记录（替代本地 SQLite） | 🟡 脚本与配置已就绪 | [`deploy/huawei/rds-init.sql`](deploy/huawei/rds-init.sql) |
| **DCS for Redis** | 运行状态缓存、并发执行锁 | 🟡 配置已就绪 | [`docker-compose.huawei.yml`](deploy/huawei/docker-compose.huawei.yml) |
| **SWR + CCE** | 镜像托管与云上部署 | 🟡 清单已就绪 | [`cce-deployment.yaml`](deploy/huawei/cce-deployment.yaml) |
| **OBS** | 成果物归档与分享 | 🟡 配置已就绪 | [`deploy/huawei/`](deploy/huawei/) |
| **盘古 / ModelArts** | 模型推理（代金券申请中） | ⚪ 规划中，当前支持任意 OpenAI 兼容端点 | Connect Hub |

> 「🟡 已就绪」= 配置文件、初始化脚本、部署清单都在仓库里，填入 AK/SK 与实例地址即可运行；不代表已产生线上计费实例。

部署步骤、环境变量、账号权限清单见 [docs/HUAWEI_CLOUD.md](docs/HUAWEI_CLOUD.md)。

---

## 📚 文档导航

参赛要求交五份材料，这里直接对上号，不用在目录里翻：

| 材料 | 看这里 | 有什么 |
|---|---|---|
| 项目源代码说明 | [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) + [NOTICE.md](NOTICE.md) | 架构、执行边界、模块清单与开源/闭源划分 |
| 依赖环境 | [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md) | 桌面版 / 云上容器 / 技能包三套依赖，含锁定版本与华为云服务规格 |
| 部署指导 | [docs/HUAWEI_CLOUD.md](docs/HUAWEI_CLOUD.md) + [`deploy/huawei/`](deploy/huawei/) | CodeArts、RDS、DCS、SWR、CCE、OBS 的逐步命令与清单 |
| 使用文档 | [docs/USER_GUIDE.md](docs/USER_GUIDE.md) + [docs/INSTALL.md](docs/INSTALL.md) | 8 个界面逐个讲（含实机截图）、安装与排错 |
| 开源许可证说明 | [docs/LICENSE-GUIDE.md](docs/LICENSE-GUIDE.md) | MIT 中文释义、可做/不可做、第三方依赖许可证明细 |

其他：[技能规范](docs/SKILL_SPEC.md) · [常见问题](docs/FAQ.md) · [设计规范](docs/DESIGN_SYSTEM.md) · [参赛作品说明](docs/COMPETITION.md)

---

## 🚀 30 秒上手

### 方式一：直接运行（推荐，免安装）

**① 下载** → [Releases · v0.4.1](../../releases/latest) → 在 **Assets** 里点 `FlowOS-0.4.1-windows-x64.exe`（47.7 MB）

**② 双击** 运行。存放路径不要含中文、空格，也不要放在 OneDrive 同步目录。

- 无需安装 Python / Node / 数据库
- 单文件 46 MB，内含运行时与前端资源
- 首次启动 3–5 秒（解压运行时 + 初始化数据库）
- 存放路径**不要**含中文、空格，也不要放在 OneDrive 同步目录

> SmartScreen 会提示「未知发布者」（未购买代码签名证书），点「更多信息 → 仍要运行」。
> 校验：`SHA256 = d157e98aa886d2f54e0b9de137bbc9295cc859245dfe04a81bf8ad54c9af11e6`

### 方式二：只用技能包，不装软件

技能包就是 Markdown + YAML front matter，任何支持 system prompt 的模型都能直接吃：

```bash
git clone https://github.com/kong50/FlowOS.git
cat FlowOS/skills/architecture-review-adr/SKILL.md
```

### 方式三：云上部署（华为云 CCE）

```bash
cd deploy/huawei
cp .env.huawei.example .env
# 填入 AK/SK、RDS、Redis 连接信息
bash build-and-push.sh          # 构建并推送镜像至 SWR
kubectl apply -f cce-deployment.yaml
```

详细步骤与排错见 [docs/HUAWEI_CLOUD.md](docs/HUAWEI_CLOUD.md)。

---

## 📦 技能包

仓库内含 14 个可直接使用的技能包，覆盖四类真实工作场景：

| 技能包 | 一句话作用 | 领域 |
|---|---|---|
| [`architecture-review-adr`](skills/architecture-review-adr/SKILL.md) | 按质量属性评估架构方案，并留下可追溯的决策记录 | 工程 |
| [`product-requirements-roadmap`](skills/product-requirements-roadmap/SKILL.md) | 把客户问题翻译成可测试的需求与排期 | 产品 |
| [`project-delivery-risk-control`](skills/project-delivery-risk-control/SKILL.md) | 目标 → 工作包 / 里程碑 / 责任人 / 缓解措施 | 交付 |
| [`customer-interview-insights`](skills/customer-interview-insights/SKILL.md) | 设计合规的用户访谈，并把原话整理成带证据的洞察 | 研究 |
| [`customer-competitor-research`](skills/customer-competitor-research/SKILL.md) | 建立有证据链的客户画像与竞品矩阵 | 市场 |
| [`business-data-analysis-review`](skills/business-data-analysis-review/SKILL.md) | 从结构化数据做可复现的 KPI / 漏斗 / 同期群分析 | 分析 |
| [`financial-budget-scenarios`](skills/financial-budget-scenarios/SKILL.md) | 经营假设 → 预算驱动 → 现金跑道 → 情景敏感性 | 财务 |
| [`sales-proposal-value-design`](skills/sales-proposal-value-design/SKILL.md) | 基于调研证据的客户方案与可量化价值主张 | 销售 |
| [`structured-hiring-interview`](skills/structured-hiring-interview/SKILL.md) | 公平、与岗位相关的面试标准与评分卡 | 人力 |
| [`gtm-launch`](skills/gtm-launch/SKILL.md) | 定位 → 上市策略 / 渠道内容 / 衡量框架 | 增长 |
| [`knowledge-vault`](skills/knowledge-vault/SKILL.md) | 把散落资料整理成可维护、可链接的知识库 | 知识管理 |
| [`literature-review`](skills/literature-review/SKILL.md) | 检索 → 筛选 → 证据综合 → 研究空白 | 学术 |
| [`citation-factcheck`](skills/citation-factcheck/SKILL.md) | 审计事实、数字、引语与引用是否站得住 | 学术 |
| [`research-figure-poster`](skills/research-figure-poster/SKILL.md) | 把已核验的研究内容组织成图表与高密度海报 | 学术 |

每个包只有一个文件，结构统一：**front matter 声明能力 → 输入契约 → 执行步骤 → 输出结构 → 质量红线 → 反例**。

写自己的：看 [docs/SKILL_SPEC.md](docs/SKILL_SPEC.md) 与 [examples/my-first-skill/](examples/my-first-skill/SKILL.md)。

---

## 🧩 节点与执行模型

工作流是一张 DAG，引擎只认这几种节点：

| 节点 | 作用 | 关键约束 |
|---|---|---|
| `input` | 注入本次运行的输入与文件 | 单入口 |
| `ai` | 调用已配置的 OpenAI 兼容端点（含华为云盘古） | 无密钥时返回**明确标注**的本地兜底结果，不假装思考过 |
| `condition` | 求值小型安全算子集，走 `true` / `false` 分支 | 不做任意代码执行 |
| `code` | 白名单文本 / JSON 变换 | 无网络、无文件系统、无 `eval` |
| `loop` | 有界迭代同一变换 | 硬上限，禁止死循环 |
| `approval` | 暂停，等人点确认再继续 | 明确的人工闸门 |
| `output` | 产出 Markdown 成果物 | 可下载、可复制 |

设计取舍写在 [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md)：**宁可少一个功能，也不要多一条不可解释的执行路径。**

---

## 🔒 开源范围

本仓库是 **开放生态层**。边界写在这里，不藏在许可证小字里：

| 内容 | 是否在本仓库 | 许可 |
|---|---|---|
| 14 个技能包（`skills/`） | ✅ | MIT |
| 技能 / 工作流规范（`docs/SKILL_SPEC.md`） | ✅ | MIT |
| 华为云部署清单与初始化脚本（`deploy/huawei/`） | ✅ | MIT |
| 架构说明、设计系统、使用文档、参赛材料 | ✅ | MIT |
| 桌面版可执行文件（Releases 附件） | ✅ | 免费使用，不含源码 |
| **核心执行引擎、规划器、提示编排、数据模型** | ❌ | 闭源，保留所有权利 |

为什么这么切：规范和方法论值得被复制，引擎和调优是产品。

**关于赛事开源要求**：赛规要求入围总决赛的作品开源项目源代码。完整源码（含引擎）在私有仓库维护，可按组委会要求向评审组开放评审权限；本仓库开放的是可复现、可二次开发的生态层与部署层。

完整条款见 [NOTICE.md](NOTICE.md) 与 [TRADEMARK.md](TRADEMARK.md)。

---

## 🗂 仓库结构

```
FlowOS/
├── README.md                  # 你正在看的
├── README_EN.md               # English
├── LICENSE / NOTICE.md        # MIT + 开源范围
├── CONTRIBUTING.md            # 贡献指南（技能包优先）
├── skills/                    # 14 个技能包
├── examples/
│   ├── my-first-skill/        # 从零写一个技能包
│   └── workflow-samples/      # 工作流 JSON 样例
├── download/                  # 校验值（可执行文件在 Releases 附件）
├── deploy/huawei/             # 华为云部署：RDS 初始化、Redis、CCE、SWR
├── docs/
│   ├── COMPETITION.md         # 参赛作品说明（评审必读）
│   ├── HUAWEI_CLOUD.md        # 华为云资源接入与部署
│   ├── SKILL_SPEC.md          # 技能包规范 v1
│   ├── ARCHITECTURE.md        # 设计取舍
│   ├── INSTALL.md / USER_GUIDE.md / FAQ.md
│   ├── DESIGN_SYSTEM.md
│   ├── PUBLISH.md             # 发布与协作手册
│   ├── huawei/                # CodeArts 使用记录与证据模板
│   ├── maintainers/           # 维护者手册
│   └── assets/                # banner、界面截图、社交预览图
├── scripts/                   # 技能包校验、华为云配置自检
├── community/                 # 社区协作模板
└── .github/                   # issue / PR 模板、CI
```

---

## ✅ 参赛材料清单

| 赛规要求 | 本仓库对应 | 状态 |
|---|---|---|
| 项目源代码 | `skills/`、`deploy/`、`scripts/`、`docs/`；架构与边界见 [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) | ✅ |
| 依赖环境 | [docs/DEPENDENCIES.md](docs/DEPENDENCIES.md)（锁定版本矩阵）、`deploy/huawei/` | ✅ |
| 部署指导 | [docs/HUAWEI_CLOUD.md](docs/HUAWEI_CLOUD.md)、[`deploy/huawei/`](deploy/huawei/) | ✅ |
| 使用文档 | [docs/USER_GUIDE.md](docs/USER_GUIDE.md)（含 8 张实机截图）、[docs/INSTALL.md](docs/INSTALL.md) | ✅ |
| 开源许可证说明 | [LICENSE](LICENSE)、[NOTICE.md](NOTICE.md)、[docs/LICENSE-GUIDE.md](docs/LICENSE-GUIDE.md)（中文释义 + 第三方依赖明细） | ✅ |
| Demo 截图 | `docs/assets/screens/`（8 张真实界面，全分辨率 PNG 见 [Release v0.4.1](https://github.com/kong50/FlowOS/releases/tag/v0.4.1) 附件 `FlowOS-screens-2560.zip`） | ✅ |
| 演示视频 | [docs/assets/demo/flowos-demo.mp4](docs/assets/demo/flowos-demo.mp4)（5 分 28 秒实机录屏，封面 [poster](docs/assets/demo/flowos-demo-poster.jpg)） | ✅ |
| 作品信息收集表 / PPT | 文案素材见 [docs/COMPETITION.md](docs/COMPETITION.md) | ⏳ 待排版 |

---

## 🤝 参与贡献

1. **说一句哪里不对** → 提 [Issue](.github/ISSUE_TEMPLATE/bug_report.yml)
2. **交一个技能包** → 复制 [examples/my-first-skill](examples/my-first-skill/SKILL.md)，CI 自动校验
3. **改部署脚本** → 华为云相关改动请附 `hcloud` 版本与地域

细则见 [CONTRIBUTING.md](CONTRIBUTING.md)。

---

## 🗺 Roadmap

- [x] 技能包规范 v1 + 14 个官方技能包
- [x] Windows 免安装桌面版
- [x] 华为云部署清单（RDS / Redis / CCE / SWR）
- [ ] macOS / Linux 构建
- [ ] `flowos` CLI：脱离 GUI 跑技能包
- [ ] 盘古大模型接入（代金券审批后）
- [ ] 技能包市场索引

完整版见 [ROADMAP.md](ROADMAP.md)。

---

## 许可证

本仓库内容采用 [MIT License](LICENSE)。核心引擎不在本仓库，不适用该许可，详见 [NOTICE.md](NOTICE.md)。

「FlowOS」名称与 Logo 为项目标识，衍生分发请遵守 [TRADEMARK.md](TRADEMARK.md)。

<p align="center">
  <sub>如果这个东西省了你一次重复劳动，点个 ⭐ 就是最便宜的感谢。</sub>
</p>
