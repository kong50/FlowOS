# 贡献指南

先谢谢你愿意花时间。为了让你的 PR 别卡在评审里三周，请花 3 分钟读完。

## 最快的贡献：交一个技能包

不需要懂 TypeScript、Python、Rust，也不需要把项目跑起来。技能包就是 Markdown。

```bash
# 1. fork 本仓库，然后
git clone https://github.com/kong50/FlowOS.git
cd FlowOS

# 2. 复制模板
cp -r examples/my-first-skill skills/your-skill-name

# 3. 改 SKILL.md，然后本地校验
python scripts/validate_skills.py

# 4. 提交
git checkout -b skill/your-skill-name
git add skills/your-skill-name
git commit -m "feat(skill): add your-skill-name"
git push origin skill/your-skill-name
```

然后在 GitHub 上开 PR，用 `New skill pack` 模板。

### 技能包的验收标准

一个技能包会被合并，当且仅当：

1. **`name` 与 `description` 在 front matter 里**，description 一句话说清「给谁、解决什么、产出什么」，不超过 200 字符
2. **有明确的输入契约**：需要用户提供什么，缺了怎么办
3. **有可执行的步骤**，而不是「请模型自行发挥」
4. **有输出结构**：最终交付物长什么样，至少给出骨架
5. **有质量红线**：什么情况下必须停下来问人、什么话不能说
6. **不包含真实个人信息、内部数据、未授权的第三方文本**
7. **不承诺它做不到的事**：没有联网能力就不要写「实时抓取」，没有付费接口就不要写「自动投放」

第 7 条是硬线。技能包写得天花乱坠、跑起来啥也不干，最后坏的是整个仓库的信誉。

### 命名规范

- 目录名用小写连字符：`customer-interview-insights`
- 目录名 = 文件名主体，一个技能包一个目录一个 `SKILL.md`
- 不要叫 `test`、`demo`、`new-skill`

## 文档贡献

错别字、断链、过期截图、说不清楚的段落，都值得一个 PR。中文文档和英文文档都收；只改一种语言也可以，另一种我们补。

## Bug 报告

用 [bug_report.yml](.github/ISSUE_TEMPLATE/bug_report.yml)，必须包含：

- 系统版本（Windows 10/11、macOS 版本、发行版）
- FlowOS 版本（设置页可见，或 exe 文件名）
- 复现步骤：从打开应用到出问题，一步一步
- 截图或日志（`%APPDATA%\FlowOS\logs\` 下）

只说「打不开」「有问题」的 issue，会被要求补信息，然后就没有然后了。

## 提交信息

用 Conventional Commits，一个类型前缀就够：

```
feat(skill): add pricing-strategy-review
fix(docs): correct install path on macOS
docs(spec): clarify loop node limit
chore(ci): bump validate script
```

## 分支与合并

- `main` 受保护，不能直接 push
- PR 需要至少 1 个维护者 approve，CI 通过
- 合并方式用 Squash merge，保持历史干净
- 一个 PR 只做一件事，别顺手重构别人的文件

## 开发者原产地证明（DCO）

PR 描述里勾选 `I certify the DCO`，表示你确认自己有权提交这些内容，且允许项目以 MIT 许可分发。我们不用 CLA，不想让你签一份看不懂的法律文件。

## 行为准则

参与即表示同意 [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md)。技术争论可以很凶，人身攻击一次就够出局。
