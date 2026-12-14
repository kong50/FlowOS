# 发布手册（维护者用）

仓库已经在本地整理好并提交完毕（`git log` 有记录，75 个文件全在版本控制里）。
你不需要重新 `git init`、不需要重新 `git add`，只需要按下面顺序做三件事。

---

## 0. 三十秒速览

```bash
# ① 换成你的名字（必须做，否则仓库里所有链接都指向一个不存在的人）
python scripts/setup_repo.py --owner 你的GitHub用户名 --email 你的邮箱

# ② 在 github.com/new 建一个空的 Public 仓库，名字 FlowOS，什么都别勾
#    然后接上远端
git remote add origin https://github.com/你的用户名/FlowOS.git

# ③ 推
git push -u origin main
```

推完刷新页面，README 应该直接渲染出来。**然后再花 10 分钟做第 6 步的「门面」**——同样的代码，做过门面和没做过，star 数差一倍。

---

## 0.1 什么东西放到哪里

这是最容易搞混的一块，先定死规矩：

| 内容 | 放哪里 | 说明 |
|---|---|---|
| 14 个技能包（`SKILL.md`） | 仓库 `skills/` | 这是别人愿意 star 的唯一理由，必须在显眼位置 |
| 规范、架构、安装、参赛材料 | 仓库 `docs/` | 全部 Markdown，GitHub 直接渲染 |
| 华为云部署清单 | 仓库 `deploy/huawei/` | 可运行的 YAML / SQL / Dockerfile，不是占位 |
| 桌面版 exe | 仓库 `download/` **和** Release 附件 | 两处都放：仓库里方便直接下载，Release 里攒下载量 |
| 产品截图 | 仓库 `docs/assets/screens/` | PNG 原图进 PPT，WebP 进 README |
| 社交预览图 | 上传到 Settings → Social preview | 文件放 `docs/assets/social-preview.png` |
| 演示视频 | Release 附件或 B 站/华为云空间外链 | 别塞进 Git，几十兆的视频会把 clone 拖死 |
| 工作流引擎源码 | ❌ 不进仓库 | 边界写死在 [NOTICE.md](../NOTICE.md) |
| `.env` / AK/SK / 数据库 / 用户数据 | ❌ 永远不进仓库 | 一旦推上去，历史洗不掉 |
| `node_modules` / 构建中间产物 | ❌ 不进仓库 | `.gitignore` 已经拦住了 |

一条判断标准：**别人 clone 下来能不能直接用？能，就进仓库；只是你自己构建时才需要的，就不进。**

---

## 第 1 步：替换占位符

仓库里有 `<owner>`、`<your-name>`、`<your-domain>`、`OWNER` 四种占位符，一共 11 处，分布在 8 个文件里。不改的话，issue 模板、clone 命令、安全邮箱全是死链，第一印象直接崩。

### 用脚本（推荐，10 秒）

```bash
cd flowos-open
python scripts/setup_repo.py --owner 你的GitHub用户名 --email 你的邮箱
```

脚本会打印每个文件改了几处，最后自动复检一遍有没有残留。想顺手把提交作者也改掉，加 `--commit`。

### 手动核对（脚本跑完扫一眼）

| 文件 | 改什么 |
|---|---|
| `.github/ISSUE_TEMPLATE/config.yml` | `github.com/OWNER/` ×3 —— 不改，issue 页三个入口全 404 |
| `README.md` / `README_EN.md` | clone 命令里的 `<owner>` |
| `CONTRIBUTING.md` | `<your-name>` |
| `docs/INSTALL.md` / `docs/HUAWEI_CLOUD.md` | clone 命令里的 `<owner>` |
| `SECURITY.md` / `CODE_OF_CONDUCT.md` | `<your-domain>`，换成你真的会看的邮箱 |

> 举报邮箱别写一个你不看的地址。写了 `security@example.com` 却半年不登录，比不写更糟。

---

## 第 2 步：确认仓库是干净的

仓库已经初始化过，这一步只是复查。**push 之前一定要跑**：

```bash
# 1. 工作区应该是干净的
git status --short

# 2. 身份要换成你自己，否则提交历史里挂着一个假名字
git config user.name "你的名字"
git config user.email "你的GitHub邮箱"
git commit --amend --reset-author --no-edit    # 把已有提交的作者改过来

# 3. 有没有密钥残留
grep -rniE "sk-[a-z0-9]{20,}|AKIA|password\s*=|PRIVATE KEY" . --exclude-dir=.git

# 4. 有没有数据库文件
find . -name "*.db" -o -name "*.sqlite" | grep -v node_modules

# 5. 最大的几个文件，确认没有意外的大东西
git ls-files | while read f; do [ -f "$f" ] && echo "$(du -k "$f" | cut -f1) $f"; done | sort -rn | head -5
```

第 5 条正常情况下只会看到 `download/` 里那个 47 MB 的 exe（有意入库）和几张截图。如果冒出别的东西，先查清楚再推。

**一旦 push，历史里就洗不掉了**——GitHub 的缓存、fork、爬虫都会留着。删文件不等于删历史，要删得用 `git filter-repo` 重写全部分支，代价很大。

---

## 第 3 步：在 GitHub 建仓库

1. 打开 https://github.com/new
2. **Repository name**：`FlowOS`（大小写会影响 URL，建议就用这个）
3. **Description**（这一行会出现在搜索结果和分享卡片里，别写「my project」）：

   ```
   把一次成功交付沉淀成可复用的 AI 工作流 · 14 个开源技能包 + 桌面运行时
   ```

4. 选 **Public**
5. **不要**勾选 Add README / .gitignore / license —— 你本地已经有了，勾了会冲突
6. 点 Create repository

---

## 第 4 步：推上去

```bash
git remote add origin https://github.com/<你的用户名>/FlowOS.git
git config http.postBuffer 524288000      # 仓库带 47MB 的 exe，缓冲区给大一点，避免中途断
git push -u origin main
```

### 认证怎么过

- **Windows 上装了 Git Credential Manager**：会弹浏览器，登录 GitHub 点授权，之后不用再输。
- **没弹窗 / 用 token**：到 <https://github.com/settings/tokens> 建一个 **classic token**，勾 `repo` 权限，密码处粘贴 token（不是账号密码）。token 只显示一次，存好。
- **开了两步验证**：账号密码一定失败，必须用 token。

### 推的时候可能遇到的三个提示

| 提示 | 要不要慌 | 处理 |
|---|---|---|
| `This repository contains large files` | 不用 | 是那个 47 MB 的 exe，低于 GitHub 100 MB 硬限制，允许 |
| `warning: LF will be replaced by CRLF` | 不用 | `.gitattributes` 已经统一了行尾，这是正常提示 |
| `RPC failed / early EOF` | 重试一次 | 网络问题。先 `git config --global http.postBuffer 524288000`，再 `git push` |

推完刷新页面，README 应该自动渲染出来。**如果 banner 图裂了，检查 `docs/assets/banner.svg` 是否真的提交了**（`.gitignore` 里的 `*.svg` 例外规则要生效）。

推成功后立刻确认三件事：仓库首页有图、`skills/` 目录能点进去、`download/` 里的 exe 显示 47.7 MB。

---

## 第 5 步：Gitee 镜像（赛规要求 Gitee / GitHub 双通道）

赛规写的是「开源至 Gitee、GitHub 等社区」。国内评委打开 Gitee 更快，别省这一步。

1. 登录 <https://gitee.com> → 右上角 **+** → **新建仓库**
2. 仓库名 `FlowOS`，选 **公开**，**不要**初始化 README（否则会冲突）
3. 本地加第二个 remote 并推送：

```bash
git remote add gitee https://gitee.com/<你的用户名>/FlowOS.git
git push -u gitee main
```

4. 之后每次更新，两个远端一起推：

```bash
git push origin main && git push gitee main
```

5. 在 Gitee 仓库页 → **管理** → **仓库镜像管理** → 添加 GitHub 为镜像源，可设置自动同步（需要 GitHub 私人令牌）

> Gitee 会扫描开源仓库里的敏感信息与违规内容，推之前确认没有 `.env`、密钥、真实用户数据。

---

## 第 6 步：仓库门面（10 分钟，性价比最高）

点仓库右上角 **⚙ Settings**，逐项填：

### About（右上角齿轮）

| 字段 | 填什么 |
|---|---|
| Description | 同第 3 步那句 |
| Website | 有在线 demo 就填，没有就留空（别填假的） |
| Topics | 见下 |

Topics 一次加 8–12 个，这是 GitHub 站内搜索的主要入口：

```
ai-workflow  workflow-automation  agent-skills  prompt-engineering
huawei-cloud  codearts  huawei-ict  local-first  react  fastapi
desktop-app  productivity  llm  no-code
```

### Social preview（分享卡片图）

Settings → General → Social preview → Upload image

用 `docs/assets/social-preview.png`（1280×640）。没上传的话，别人在 Twitter / 微信 / Slack 里分享你的仓库，显示的是一个灰底默认图——点击率差一半不止。

### Features

- ✅ **Discussions**：给用户一个「不确定是不是 bug」的出口，能挡掉一半低质量 issue
- ✅ **Issues**：默认开着
- ❌ **Projects / Wiki**：前期别开，空着比没有更难看

### Releases

见第 8 步。

---

## 第 7 步：添加共创队友（协作者）

这是你问的核心问题，分两种情况。

### 情况 A：个人仓库 + 几个人（最简单）

1. 打开 `https://github.com/<你的用户名>/FlowOS/settings/access`
2. 点 **Add people**
3. 输入对方的 **GitHub 用户名** 或 **注册邮箱**（用户名更可靠，邮箱重名会加错人）
4. 选角色（见下表）
5. 点 **Add <用户名> to this repository**
6. 对方会收到邮件 + GitHub 通知，**必须点接受**才生效。没接受之前，列表里显示 `Pending invite`

### 角色怎么选

| 角色 | 能干什么 | 给谁 |
|---|---|---|
| **Read** | 看代码、提 issue、开 PR（fork 方式） | 外部观察者、早期用户 |
| **Triage** | 管理 issue / PR 标签、指派、关闭 | 帮忙管 issue 的社区志愿者 |
| **Write** | 直接 push 分支、合并 PR（若允许） | 核心开发者 |
| **Maintain** | 改仓库设置以外的一切，管 releases、管 issue | 长期共同维护者 |
| **Admin** | 改设置、删仓库、加人 | 只给你自己和绝对信任的人 |

**建议**：日常协作者给 `Write`，长期搭档给 `Maintain`，`Admin` 不超过 2 个人。

给多了不是慷慨，是给自己埋雷——`Admin` 能删仓库，也能把你踢出去。

### 情况 B：多人长期协作（推荐升级成 Organization）

人超过 5 个、或者要分「核心 / 社区」两档权限时，用组织：

1. 右上角头像 → **Settings** → **Organizations** → **New organization**
2. 选 **Free** 计划（公开仓库无限协作，够用）
3. 建一个 Team，例如 `core`，把队友拉进去
4. 仓库 → Settings → Collaborators and teams → **Add teams** → 选 `core` → 给 `Write`
5. 想给某个人特殊权限时，再单独加人覆盖

组织的好处：权限按组管、有人离职只踢一个组、仓库所有权不绑在个人账号上。

### 加人之后必须做的两件事

**① 保护 main 分支**（防止队友一个手滑 push 把仓库搞崩）

Settings → Branches → Add branch protection rule：

- Branch name pattern：`main`
- ✅ Require a pull request before merging
- ✅ Require approvals：1
- ✅ Require status checks to pass（选 `Validate skills`）
- ✅ Do not allow bypassing the above settings

**② 定好规矩再拉人**

把 [CONTRIBUTING.md](../CONTRIBUTING.md) 发给他，尤其是「一个 PR 只做一件事」和提交信息格式。规矩写在前面叫规范，写在后面叫吵架。

---

## 第 8 步：发第一个 Release

1. 仓库右侧 **Releases** → **Create a new release**
2. **Choose a tag**：输入 `v0.4.1`，点 `Create new tag on publish`
3. **Release title**：`FlowOS 0.4.1 — 开源生态首发`
4. **Describe this release**：

   ```markdown
   ## 首次开源发布

   - 14 个官方技能包（MIT）
   - 技能包规范 v1
   - Windows x64 桌面版（免安装，单文件）

   ### 下载
   - `FlowOS-0.4.1-windows-x64.exe`（47.7 MB，下方 Assets 直接下载）
   - 也可以直接从仓库 `download/` 目录取，内容相同

   ### 校验
   SHA256: d157e98aa886d2f54e0b9de137bbc9295cc859245dfe04a81bf8ad54c9af11e6

   ### 已知问题
   - 无代码签名，SmartScreen 会提示未知发布者（点「更多信息 → 仍要运行」）
   - 仅支持 Windows x64
   - 首次启动 3–5 秒，属正常解压
   ```

5. **附件**：把 `download/FlowOS-0.4.1-windows-x64.exe` 拖进去（单个附件上限 2 GB，够用）

   > 仓库 `download/` 里已经有一份了，Release 再挂一份不是重复劳动：仓库里的那份额外贡献 clone 体积，Release 附件才是真正被下载的那个，GitHub 会统计下载量——这是评审能看到的「有人真的在用」信号。

6. 勾选 **Set as the latest release**
7. Publish release

### 校验值怎么来

仓库里 `download/SHA256SUMS.txt` 已经有现成的，直接复制。要重新算：

```bash
sha256sum download/FlowOS-0.4.1-windows-x64.exe     # Linux / Git Bash
```

```powershell
Get-FileHash .\download\FlowOS-0.4.1-windows-x64.exe -Algorithm SHA256   # PowerShell
```

### 为什么必须有 Release

因为 90% 的人不会装 Python 和 Node。一个「下载→解压→双击」的入口，能把试用率提高一个数量级。
没有 Release 的开源项目，本质上只是一份公开的源码存档。

---

## 第 9 步：把 Discussions 开起来

Settings → General → Features → ✅ Discussions

然后建 4 个分类：

| 分类 | 用途 |
|---|---|
| 📣 Announcements | 只你发，版本公告 |
| 💡 Ideas | 功能想法 |
| 🙋 Q&A | 用法问题（把「有答案」的标记为已解决） |
| 🛠 Show and tell | 别人展示自己的技能包 |

第一个帖子自己发：`欢迎来到 FlowOS Discussions，先说清这个项目不做什么`。把边界写在开头，能省掉后面一百条「为什么不做 X」。

---

## 第 10 步：发布后 24 小时清单

- [ ] 自己用无痕窗口打开仓库，从头读一遍 README，看有没有裂图、断链、看不懂的句子
- [ ] 点一遍所有链接（尤其 issue 模板里的）
- [ ] 用手机打开一次，看表格和 banner 有没有溢出
- [ ] 在 Releases 里下载一次自己的包，解压、双击、跑通一个技能
- [ ] 给仓库点第一个 star（不寒碜，很多人这么干）
- [ ] 把链接发到一个真实有人用的地方（见 [GROWTH.md](maintainers/GROWTH.md)）

---

## 第 11 步：日常维护节奏

| 频率 | 动作 |
|---|---|
| 每天 10 分钟 | 回 issue / PR，哪怕是「收到了，这周看」 |
| 每周 | 合并至少一个外部 PR，或自己提交一次 |
| 每两周 | 发一个 patch release，哪怕只改文档 |
| 每月 | 更新 ROADMAP，关掉不做的，写清新的 |

**连续 30 天没有任何提交的仓库，会被人当成弃坑。** 哪怕只改一个错别字，也比停在原地好。

---

## 附：常见翻车

| 症状 | 原因 | 处理 |
|---|---|---|
| banner 不显示 | 用了相对路径但文件没提交 | `git ls-files docs/assets/` 检查 |
| badge 全灰 | 用了 dynamic badge 但仓库名不对 | 换成静态 shields.io badge |
| issue 模板不生效 | 文件不在 `.github/ISSUE_TEMPLATE/` 或 YAML 缩进错 | 用 GitHub 网页版编辑器校验 |
| CI 一直红 | 技能包没通过 `validate_skills.py` | 本地先跑一遍 |
| push 被拒（large file） | 提交了大文件 | `git rm --cached` 后 commit，再 push |
| 加了人但对方没权限 | 邀请还在 pending | 让对方查邮件 / 通知，点接受 |
