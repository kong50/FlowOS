# 首发文案（直接复制粘贴用）

> 三个渠道三套语气，别一份稿子投到底——V2EX 讨厌营销腔，小红书讨厌技术腔，HN 讨厌任何腔。
> 发之前把方括号占位符换掉。

---

## 一、HelloGitHub 投稿（优先级最高）

中文圈单点最强。收录一期，正常能带 100–1000 star，而且来的人是真会用的。

**投稿入口**：https://github.com/521xueweihan/HelloGitHub/issues/new/choose → 选「推荐项目」

**推荐语（500 字以内，直接贴）**：

```
项目名称：FlowOS
项目地址：https://github.com/kong50/FlowOS
项目简介：把一次成功交付沉淀成可复用、可版本化的 AI 技能包。内置 14 个开箱可用的技能包（架构评审、竞品调研、结构化面试、文献综述等），每份都是可读的 Markdown 规范 + 可执行的节点图，配自动化校验脚本与 CI。附带 Windows 免安装桌面版，不需要 Python/Node/数据库。

推荐理由：
多数人每天重复做同一件事——把自己的背景、要求、"什么算做好了"重新讲一遍给 AI 听。FlowOS 换了个路子：把成功的那一次固化成 Skill 包，下次直接复用、可 diff、可版本回滚。技能包本体是纯 Markdown，不接受工具链绑架，不用它也能直接读来当 prompt 模板用。
```

**注意**：等 star 数破 50 再投，通过率明显更高。现在 0 star 投稿容易被当成自嗨。

---

## 二、V2EX › 分享创造

**标题**（别用「分享一个」开头，那是被划走的信号）：

```
把"教 AI 干活"这件事做成了可版本化的技能包，开源了 14 个
```

**正文**（口语，别列一堆特性表）：

```
做这个东西的起点很土：我每天要在 AI 面前重新自我介绍一遍。

同一份竞品分析，今天做完觉得"这就是我要的"，明天换个赛道，还是从头教——我的背景、我的判断标准、我不要什么样的废话。教完一次就丢了，下次重建。

所以做了 FlowOS，核心就一件事：把一次成功的交付沉淀成一个 Skill 包。这个包同时是三样东西——给模型看的规范（Markdown）、给引擎跑的 DAG（节点、连线、变量）、给三个月后的我看的变更历史。

现在开了 14 个包：架构评审、需求路线图、交付风控、用户访谈、竞品调研、经营分析、预算情景、销售方案、结构化面试、GTM、知识库、文献综述、事实核查、研究海报。都是纯 Markdown，你不装我的东西也能直接拿来当 prompt 模板使——这点我特意保证了，不想做工具链绑架。

规范也一起开了（front matter 字段、节点类型、边规则、变量引用、安全边界），配了 S1–S8 校验脚本，PR 上来 CI 自动跑。

说清楚边界，省得后面扯皮：**引擎闭源**，只发编译好的 Windows 桌面版（单文件，不用装 Python/Node/数据库）。技能包、规范、文档、部署套件是 MIT。这不算严格意义的开源项目，我在 README 第一屏和 NOTICE.md 里都写明了。

这个项目还是 2026 华为 ICT 大赛创新赛的参赛作品，所以 `deploy/huawei/` 里有套现成的 RDS + CCE + SWR 部署配置。

地址：https://github.com/kong50/FlowOS

想听两件事：
1. 你手头有没有那种"每周都要重做一遍"的活儿？我想知道下一个技能包该做什么。
2. 规范里哪个设计你觉得别扭？现在改还来得及，晚了就是历史包袱。
```

**发帖时间**：工作日 10:00–11:00 或 14:00–15:00。周末别发，沉得快。
**发完守着**：前 30 分钟必须回帖，V2EX 的排序看早期互动。

---

## 三、小红书

**封面文字**（三行，字号递减）：

```
我把每天教 AI 的话
存成了一个文件夹
现在它自己会干了
```

**正文**：

```
每天跟 AI 说同样的话，说到想砸键盘。

"我是做 B 端的""别写那种营销味的开头""表格要能直接贴进周报"——
这些话我一周要说五遍。教完就没了，第二天从零开始。

后来我换了个做法：把做得最顺的那一次，整个存下来。

不是存聊天记录（那个没法复用），是存成一份「技能包」：
· 输入什么、输出什么，写死在开头
· 具体怎么一步步干，画成流程图
· 什么算做好了、什么绝对不能干，单独列一段

现在我手上有 14 个：竞品调研、用户访谈、经营分析、预算推演、面试评估、文献综述……
要用的时候点一下，把材料丢进去，它按我上次认可的那套流程跑完，中间关键节点会停下来问我一句"确认继续吗"。

最爽的是能改。跑出来不满意，不是重新教一遍，是回去改那一条规则，改完存成新版本。三个月后我能看见自己当时的判断是怎么变的。

做了个 Windows 桌面版，双击就能用，不用装 Python 那些。
代码开源在 GitHub 了，14 个技能包都能直接下，就算不用我的软件，拿去当提示词模板也行。

搜 FlowOS 就能找到。评论区想问问：
你最想让它替你干的那件"每周都要重做一遍"的事，是什么？
```

**标签**：`#AI工具` `#效率工具` `#工作流` `#开源项目` `#打工人自救` `#提示词` `#AI办公`

**配图**：`docs/assets/screens/` 里 8 张真机截图，第 1 张放 Dashboard（23 个技能那张），别放 banner。

---

## 四、Show HN（技术要求最高，收益也最高）

**标题**（HN 规则：不许 Clickbait，直接说做了什么）：

```
Show HN: FlowOS – Capture one successful AI delivery as a reusable skill pack
```

**正文**：

```
Author here. The problem I kept hitting: every day I re-explain myself to an LLM —
my context, my standards, what "good enough to ship" means for this task. I get one
great output, then lose the setup that produced it.

FlowOS treats that setup as an artifact. A "skill" is three things at once:

- a readable spec (Markdown with front matter: declared inputs/outputs)
- an executable DAG (typed nodes, edges, variable refs)
- a version history you can diff

Repo ships 14 skill packs (architecture review, competitive research, structured
interviewing, literature review, etc.), the v1 spec, and S1–S8 validation rules with
a CI check. Packs are plain Markdown — usable as prompt templates even if you never
run the engine.

Boundary, stated plainly up front: the engine is closed source, distributed only as a
compiled Windows x64 binary. Packs, spec, docs and the Huawei Cloud deploy configs are
MIT. So it's an open ecosystem layer, not an OSI open-source project — I say so in the
first screen of the README rather than letting people discover it later.

Things I'd genuinely like critiqued:
1. The node type taxonomy in docs/SKILL_SPEC.md — did I over-constrain it?
2. Whether "spec + DAG + history" is the right decomposition, or whether the history
   part is a solution looking for a problem.
3. The validation rules: too strict to be useful, or too loose to catch anything?

https://github.com/kong50/FlowOS
```

**发帖时间**：周二或周三，美东时间 08:00–09:00（北京 20:00–21:00）。首日 20 star 决定能不能进 Trending。
**注意**：HN 上主动说"引擎闭源"会掉分，但被扒出来会归零。选前者。

---

## 五、投递顺序（别一次全发）

| 顺序 | 渠道 | 时机 | 目的 |
|---|---|---|---|
| 1 | Discussions 首帖 | 立刻 | 让仓库看起来是活的 |
| 2 | V2EX 分享创造 | 有 20+ star 后 | 拿第一批真实用户反馈 |
| 3 | HelloGitHub 投稿 | 有 50+ star 后 | 单点最大流量 |
| 4 | 小红书 | 与 V2EX 错开 3 天 | 非技术用户，转化低但传播广 |
| 5 | Show HN | 有一版英文 README + 至少 30 star | 海外，风险最高 |

**不要**同时全渠道铺开。一次只发一个，把评论区的反馈吃透，改完 README 再发下一个。第一个渠道的差评，正好是第二个渠道的素材。
