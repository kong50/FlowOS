# 首帖（Discussions › Announcements）

> 标题：**FlowOS 0.4.1 发布：把一次成功交付沉淀成可复用的 AI 技能包**
> 分类：Announcements ｜ 置顶：是

---

## 这是什么

FlowOS 是一个**个人 AI 工作流运行时**。它不是又一个聊天框，解决的是另一个问题：

> 今天你花两小时教 AI 把一份竞品分析做到"能交差"，明天换个主题，你还得从头教一遍。

FlowOS 的做法是：把那次成功的交付**固化成一份可读、可版本化的 Skill 包**——它同时是给模型看的规范（Markdown）、给引擎跑的 DAG（节点 + 连线 + 变量）、以及给未来的你看的变更历史。

## 0.4.1 里有什么

**14 个官方技能包（MIT）**

架构评审 · 需求路线图 · 交付风控 · 用户访谈 · 竞品调研 · 经营分析 · 预算情景 · 销售方案 · 结构化面试 · GTM 上市 · 知识库 · 文献综述 · 事实核查 · 研究海报

每个包里都是一份 `SKILL.md`：front matter 声明输入输出，正文写清楚「输入 / 输出 / 质量红线」，末尾附校验规则。**不装任何东西也能读**——clone 下来直接看 `skills/architecture-review-adr/SKILL.md`。

**技能包规范 v1**

front matter 字段、节点类型、边规则、变量引用语法、安全边界，以及 S1–S8 自动化校验规则。规范在 `docs/SKILL_SPEC.md`，校验脚本在 `scripts/validate_skills.py`，CI 每次 PR 都会跑。

**Windows x64 桌面版**

单文件免安装，不需要 Python / Node / 数据库。下载：[Releases · v0.4.1](../../releases/latest)，附件 `FlowOS-0.4.1-windows-x64.exe`（45.6 MB）。

**华为云部署套件**

`deploy/huawei/`：RDS 初始化 SQL（8 张表 + 最小权限账号）、CCE Deployment（3 副本 + 探针 + HPA）、SWR 构建脚本、部署前环境自检。这份是按 2026 华为 ICT 大赛创新赛的云上要求做的，可以直接 `kubectl apply`。

## 边界说明（请先读这段）

这个仓库**不是**一个完整的开源项目，请按实际范围理解：

| 分层 | 内容 | 许可 |
|---|---|---|
| 生态层（本仓库） | 技能包、规范、文档、部署套件、桌面可执行文件 | MIT |
| 引擎层 | 执行运行时、调度、审批流、存储实现 | 闭源，仅以编译产物分发 |

引擎不开源是明确选择，不是"暂时没整理"。想自己跑引擎、接自己的模型端点，用桌面版即可；想改技能包、加自己的领域包、改规范——本仓库完全够用，而且欢迎 PR。详见 `NOTICE.md`。

## 你可以怎么参与

- **提一个你自己的技能包**：照着 `examples/my-first-skill/` 抄，跑 `python scripts/validate_skills.py`，全绿就能提 PR。这是最有价值的贡献。
- **报规范问题**：觉得某个节点类型设计得不对、某个校验规则太松/太严，开 issue 说清楚场景。
- **给 n8n / Dify / Coze 写适配包**：我们很想要这个。
- **只是想试用**：下载 exe，跑一遍你手头真在做的活儿，回帖告诉我哪里拧巴。

## 已知限制（不藏着）

- 仅 Windows x64，无 macOS / Linux 构建
- 无代码签名，SmartScreen 会提示「未知发布者」
- 技能包依赖模型端点，默认走 OpenAI 兼容接口，需自备 key
- 云端部分（RDS / Redis / CCE）需自备华为云账号

---

**仓库**：https://github.com/kong50/FlowOS
**规范**：[docs/SKILL_SPEC.md](../blob/main/docs/SKILL_SPEC.md)
**安装**：[docs/INSTALL.md](../blob/main/docs/INSTALL.md)
