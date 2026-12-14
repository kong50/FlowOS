# 安装与排错

## 一、桌面版（推荐）

### 系统要求

| 项目 | 最低 | 建议 |
|---|---|---|
| 系统 | Windows 10 1809 (x64) | Windows 11 22H2+ |
| 内存 | 4 GB | 8 GB |
| 磁盘 | 500 MB | 2 GB（留给成果物与源文件） |
| 运行时 | WebView2 Runtime | 系统一般已自带 |
| 网络 | AI 节点需要 | 可离线使用非 AI 节点 |

macOS 与 Linux 构建在 [ROADMAP](../ROADMAP.md) 中，当前未提供。

### 安装步骤

1. 从本仓库 `download/` 目录直接取 `FlowOS-0.4.1-windows-x64.exe`，或到 [Releases](../../releases) 下载最新版本
2. 解压到**不含中文、不含空格、不在 OneDrive 同步目录**的路径，例如 `D:\Apps\FlowOS\`
3. 双击 `FlowOS.exe`
4. 首次启动需要 2–5 秒（解压运行时 + 初始化数据库），不要连点

> 不要放在 `C:\Program Files\`：那里需要管理员权限写数据，会导致启动失败。
> 不要放在下载目录直接运行：更新时容易被当成新文件重复解压。

### SmartScreen 提示怎么办

首次运行会看到「Windows 已保护你的电脑」：

1. 点「更多信息」
2. 点「仍要运行」

原因：没有购买代码签名证书（一年几百到几千美元）。这是所有独立开发者的共同处境，不是文件损坏。

想更稳妥，自己校验一次哈希：

```powershell
Get-FileHash .\FlowOS.exe -Algorithm SHA256
```

与 Release 说明里的 `SHA256SUMS.txt` 对照。

### 卸载

删掉整个目录，再删 `%APPDATA%\FlowOS\`（这会一并删掉你的技能、运行记录和成果物，先备份）。

---

## 二、从技能包开始（不装软件）

技能包是纯 Markdown，任何支持长 system prompt 的模型都能用：

```bash
git clone https://github.com/kong50/FlowOS.git
cd FlowOS
ls skills/
```

把某个 `SKILL.md` 的内容贴进对话，或作为 system prompt 使用。front matter 里的 `name` 和 `description` 可以直接当触发条件。

想改？直接改文本，不需要构建。

---

## 三、常见启动失败

### 双击后窗口闪一下就没了

按顺序排查：

1. **路径里有中文或空格** → 换到 `D:\Apps\FlowOS\`
2. **放在 Program Files / 系统盘根目录** → 换目录
3. **杀毒软件拦截**（360、火绒、Defender） → 加白名单后重试
4. **WebView2 缺失** → 装 [WebView2 Runtime](https://developer.microsoft.com/microsoft-edge/webview2/)
5. **端口被占用** → 见下一条

### 提示端口被占用

FlowOS 启动时会在本地找一个空闲端口。如果反复失败：

```powershell
# 看谁占着
netstat -ano | findstr :8000
tasklist | findstr <PID>
```

关掉冲突程序，或在设置里改成「自动选择端口」。

### 启动了但界面全白

1. 等 10 秒（首次要编译资源）
2. 关掉重开
3. 还白：删 `%APPDATA%\FlowOS\webcache\`，重开
4. 依旧白：把 `%APPDATA%\FlowOS\logs\` 最新日志发到 Issue

### 数据想搬到另一台机器

复制整个 `%APPDATA%\FlowOS\` 目录即可（含数据库、源文件、密钥）。密钥在本机派生，换机后需要重新填一次模型密钥。

---

## 四、从源码构建？

**当前不提供。** 核心引擎不在本仓库，见 [NOTICE.md](../NOTICE.md)。

本仓库可以构建的只有文档与技能包校验：

```bash
git clone https://github.com/kong50/FlowOS.git
cd FlowOS
python scripts/validate_skills.py
```

需要 Python 3.9+，无第三方依赖。

---

## 五、还是要提 Issue？

用 [bug_report.yml](../.github/ISSUE_TEMPLATE/bug_report.yml)，把这三样带上，能省三轮来回：

1. Windows 版本 + FlowOS 版本
2. 从双击到出问题的完整步骤
3. 日志文件（贴在 issue 里，注意先删掉自己的密钥和隐私内容）
