# 技能包规范 v1

技能包（Skill Pack）是 FlowOS 的最小分发单位：**一个目录，一个 `SKILL.md`，纯文本。**

它同时服务两类读者：

- **人**：想知道这东西干什么、要什么输入、会产出什么
- **模型**：把 front matter 与正文当成 system prompt 的一部分，按步骤执行

规范刻意保持小。能被写进一个文件的，就不要拆成三个文件。

---

## 1. 目录结构

```
skills/
└── customer-interview-insights/
    └── SKILL.md
```

- 目录名：小写、连字符、2–40 字符，`^[a-z][a-z0-9-]{1,38}[a-z0-9]$`
- 必填文件：`SKILL.md`
- 可选文件（不参与解析，仅供人阅读）：`README.md`、`examples/*.md`
- 禁止：可执行脚本、二进制、超过 200 KB 的附件

> 为什么禁止脚本：技能包会被导入到别人的机器上。一个能执行代码的「文档」就不再是文档了。

---

## 2. Front matter

`SKILL.md` 必须以 YAML front matter 开头：

```yaml
---
name: Customer Interview & User Insights
description: Plan ethical customer research and synthesize interviews into evidence-linked insights.
version: 1.0.0
license: MIT
category: research
tags: [interview, research, synthesis]
compatibility: FlowOS Agent Skills format
metadata:
  author: your-github-handle
  upstream_reference: optional/owner-repo
---
```

### 字段定义

| 字段 | 必填 | 类型 | 约束 |
|---|---|---|---|
| `name` | ✅ | string | 可读名称，2–60 字符，Title Case 或自然短语 |
| `description` | ✅ | string | ≤ 200 字符，一句话：给谁、解决什么、产出什么 |
| `version` | 建议 | semver | `MAJOR.MINOR.PATCH` |
| `license` | 建议 | string | 建议 `MIT`，与本仓库一致 |
| `category` | 建议 | enum | `engineering` `product` `research` `market` `analysis` `finance` `sales` `people` `growth` `knowledge` `academic` |
| `tags` | 可选 | string[] | ≤ 8 个，小写 |
| `compatibility` | 可选 | string | 固定 `FlowOS Agent Skills format` |
| `metadata.author` | 建议 | string | GitHub handle |
| `metadata.upstream_reference` | 可选 | string | 方法论参考来源，`owner/repo` 形式 |

### description 的写法

一句话里塞进三个信息，缺一个都会让人划过去：

```yaml
# ❌ 说了等于没说
description: 帮助用户分析问题。

# ❌ 只有名词，没有结果
description: 竞品分析框架。

# ✅ 谁 + 干什么 + 产出什么
description: 建立有证据链的客户画像、竞品矩阵和机会假设，输出可直接进评审的市场判断文档。
```

---

## 3. 正文结构

不强求固定标题，但下面三块必须能被人找到（顺序建议一致）。中英文标题等价：

| 语义块 | 可用标题 |
|---|---|
| 输入 | `输入` / `Inputs` / `Input` |
| 输出 | `输出` / `交付物` / `Deliverables` / `Output` |
| 质量红线 | `质量红线` / `安全边界` / `Quality gates` / `Guardrails` |

推荐写成七段：

```markdown
# 技能名

## 何时使用
什么信号出现时该用它；什么情况下不该用（这一条比「何时使用」更重要）

## 输入
必填项、可选项、缺失时的处理

## 步骤
1. …
2. …
每步可验证，不要写「深入分析」这种无法判断是否完成的动作

## 输出
交付物的骨架，用代码块给出结构

## 质量红线
什么情况必须停下问人；什么话绝对不能说

## 反例
至少一个「看起来对但其实错」的例子
```

### 输入契约

写明「缺了怎么办」，比写「需要什么」有用十倍：

```markdown
## 输入

必填：
- 研究问题（一句话）
- 目标用户群体

可选：
- 已有访谈记录（Markdown / 纯文本）
- 竞品名单

缺失处理：
- 缺研究问题 → 停下来问，不要自己编一个
- 缺访谈记录 → 输出「访谈提纲 + 招募标准」，并明确标注这是计划而非结论
```

### 输出结构

````markdown
## 输出

```markdown
# <主题> 洞察报告
## 1. 结论先行（≤ 5 条）
## 2. 证据表
| 洞察 | 原话摘录 | 来源 | 置信度 |
## 3. 反证与未解问题
## 4. 下一步建议
```
````

### 质量红线

这一节是技能包的价值所在。写得越狠，输出越稳：

```markdown
## 质量红线

- 没有来源的引用一律不许出现；找不到出处就写「未验证」
- 不得把 3 个用户的说法概括为「用户普遍认为」
- 涉及未成年人、医疗、法律结论时，必须提示需要专业人士复核
- 不得虚构访谈对象、公司名、数字
- 输出中的每个数字，必须能在证据表里找到对应行
```

---

## 4. 工作流映射

技能包是「可读版本」，工作流 JSON 是「可执行版本」。两者不是一一对应，但应能互相解释。

```json
{
  "skill_id": "customer-interview-insights",
  "name": "Customer Interview & User Insights",
  "version": "1.0.0",
  "workflow": {
    "nodes": [
      { "id": "n1", "type": "input", "label": "研究问题与用户群体", "position": { "x": 80, "y": 160 } },
      { "id": "n2", "type": "ai", "label": "生成访谈提纲", "position": { "x": 340, "y": 160 },
        "config": { "prompt_ref": "steps.1" } },
      { "id": "n3", "type": "approval", "label": "人工确认提纲", "position": { "x": 600, "y": 160 } },
      { "id": "n4", "type": "ai", "label": "综合访谈证据", "position": { "x": 860, "y": 160 } },
      { "id": "n5", "type": "output", "label": "洞察报告", "position": { "x": 1120, "y": 160 } }
    ],
    "edges": [
      { "id": "e1", "source": "n1", "target": "n2" },
      { "id": "e2", "source": "n2", "target": "n3" },
      { "id": "e3", "source": "n3", "target": "n4" },
      { "id": "e4", "source": "n4", "target": "n5" }
    ],
    "settings": { "max_steps": 40 }
  }
}
```

### 节点类型

| type | 输入 | 输出 | 说明 |
|---|---|---|---|
| `input` | 用户输入、文件 | 初始上下文 | 每张图恰好一个 |
| `ai` | 上下文 | 文本 | 调用已配置端点；无端点时返回标注过的本地兜底 |
| `condition` | 上下文 | `true` / `false` 两条边 | 只支持安全算子集 |
| `code` | 上下文 | 上下文 | 白名单文本 / JSON 变换 |
| `loop` | 上下文 | 上下文 | 有界迭代，必须有 `max_iterations` |
| `approval` | 上下文 | 上下文 | 阻塞直到人工确认或驳回 |
| `output` | 上下文 | 成果物 | 至少一个 |

### 边

- 普通边：`source → target`，无标签
- 条件边：必须有 `label: "true"` 或 `"false"`
- 禁止环（`loop` 节点内部循环不算图上的环）
- 禁止孤儿节点；`input` 必须能到达每个 `output`

### 变量引用

节点配置里用 `{{ }}` 引用上游输出：

```
{{ input.text }}            本次运行的原始输入
{{ n2.output }}             节点 n2 的文本输出
{{ n2.output | truncate:2000 }}
```

不存在的变量必须在保存时校验失败，而不是运行时静默变成空字符串。静默失败是最贵的 bug。

---

## 5. 安全边界

工作流节点**不得**具备以下能力：

- `eval` / `exec` / 动态导入
- 任意 shell 命令
- 任意文件路径读写（只允许用户显式选择的文件）
- 任意网络请求（连接器须声明 scope 并获授权）

`condition` 节点支持的算子：`==` `!=` `>` `>=` `<` `<=` `and` `or` `not` `in` `contains` `is_empty`。
没有函数调用，没有属性访问，没有下标。表达式长度上限 500 字符。

---

## 6. 校验规则

CI 会对每个技能包执行 `scripts/validate_skills.py`，检查：

| 编号 | 规则 | 失败等级 |
|---|---|---|
| S1 | front matter 可解析 | error |
| S2 | `name` / `description` 存在且长度合规 | error |
| S3 | 目录名符合命名规范 | error |
| S4 | 正文含「输入」「输出」「质量红线」三个语义块（中英文标题均可） | error |
| S5 | 无 `<script>`、`javascript:`、内联 base64 可执行块 | error |
| S6 | 文件 ≤ 200 KB | error |
| S7 | `description` 不以「帮助」「用于」开头 | warn |
| S8 | `metadata.author` 存在 | warn |

本地跑一遍再提 PR，能省一轮来回：

```bash
python scripts/validate_skills.py
```

---

## 7. 版本与兼容

- `MAJOR`：输入契约或输出结构不兼容变更
- `MINOR`：新增步骤、新增可选输入、扩展输出
- `PATCH`：措辞、错别字、示例修正

`v1` 规范的技能包在 `v1.x` 引擎上必须始终可导入。破坏兼容的改动进 `v2`，并在 `CHANGELOG.md` 写迁移说明。

---

## 8. 一个最小可用技能包

````markdown
---
name: Meeting Decision Log
description: 把一场会议的原始记录整理成决策、待办与未解问题，输出可直接归档的纪要。
version: 1.0.0
license: MIT
category: product
metadata:
  author: your-handle
---

# Meeting Decision Log

## 何时使用
会议结束、有原始记录（速记 / 转写 / 聊天记录）时。纯闲聊不需要。

## 输入
必填：会议原始记录、会议主题
可选：参会人名单、上次纪要
缺失处理：无原始记录时停下来索取，不要凭主题编造。

## 步骤
1. 识别会议类型与目标
2. 抽取「已决定 / 待决定 / 被否决」三类结论
3. 抽取待办：事项、负责人、截止时间；缺负责人标 `待指派`
4. 列出未解问题与依赖
5. 用输出骨架组织成文

## 输出
```markdown
# <主题> 会议纪要（<日期>）
## 决策
## 待办
| 事项 | 负责人 | 截止 | 状态 |
## 未解问题
## 下次会议建议议程
```

## 质量红线
- 不得把「讨论过」写成「已决定」
- 没有明确负责人的待办，不许自己指派
- 原始记录里没有的数字，不许出现

## 反例
❌「团队一致同意下周上线」——原文只是「有人提到下周可能上线」。
````

---

规范的问题、歧义、想加的字段：开 Issue，标题带 `[spec]`。
