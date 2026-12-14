# CodeArts 代码智能体使用记录

> 用途：向评审证明「智能体在开发中解决了什么问题」，而不是「打开过智能体」。
> 每条记录必须有：**问题 → 提问 → 智能体建议 → 实际改动 → 结果**。缺最后一列等于没做。

填写要求：

- 会话 ID / 截图：从 CodeArts 会话历史里复制，截图存 `docs/huawei/evidence/`
- 「实际改动」写清改了哪个文件、哪一行逻辑，不要写「按建议修改」
- 只记真实发生的会话；没做的留空，不要编

---

## 记录 1 · 需求收敛

| 字段 | 内容 |
|---|---|
| 日期 | 2026-12-__ |
| 场景 | 把赛题要求 + 用户访谈记录收敛成功能清单 |
| 提问 | 「以下是赛题说明和 3 份用户访谈。请输出：① 必须做的功能 ② 明确不做的功能 ③ 每个功能的验收标准。不要给建议清单，要给判断。」 |
| 智能体建议 | （粘贴要点） |
| 实际采纳 | `ROADMAP.md` 的「明确不做」表、`docs/SKILL_SPEC.md` 的验收条目 |
| 结果 | 需求从 20 条砍到 9 条，砍掉的 11 条里有 7 条是「评审不会看但很费时间」 |
| 证据 | `evidence/codearts-01.png`、会话 ID：____ |

---

## 记录 2 · Skill 模板生成

| 字段 | 内容 |
|---|---|
| 日期 | 2026-12-__ |
| 场景 | 按 `SKILL_SPEC` 批量生成技能包骨架 |
| 提问 | 「按以下 front matter 规范，为『客户访谈洞察』生成 SKILL.md 骨架，必须包含输入契约、质量红线、反例三节。」 |
| 智能体建议 | （粘贴要点） |
| 实际采纳 | `skills/customer-interview-insights/SKILL.md` 的骨架，正文由本人重写 |
| 结果 | 单包初稿时间从 40 分钟降到 12 分钟；但生成的质量红线太软，全部重写 |
| 证据 | `evidence/codearts-02.png` |

---

## 记录 3 · 打包失败定位

| 字段 | 内容 |
|---|---|
| 日期 | 2026-12-__ |
| 场景 | PyInstaller 单文件 exe 启动即崩：`AttributeError: 'NoneType' object has no attribute 'isatty'` |
| 提问 | 「贴报错栈 + 启动器代码，问：windowed 模式下标准流为空，哪些日志调用会崩？」 |
| 智能体建议 | 指出 `sys.stdout` / `sys.stderr` 在 `--windowed` 下为 `None`，所有 `print` / 日志 handler 都会炸 |
| 实际改动 | 启动器加 `ensure_std_streams()`，在一切日志之前把 `None` 替换为 `io.StringIO`；`uvicorn.Config(log_config=None)` 关闭默认日志配置 |
| 结果 | 双击启动成功率从 0 到 100%（本机 5 次连续启动验证） |
| 证据 | `evidence/codearts-03.png` |

---

## 记录 4 · 路由 404

| 字段 | 内容 |
|---|---|
| 日期 | 2026-12-__ |
| 场景 | 桌面版刷新后白屏，直接访问 `/settings` 返回 404 |
| 提问 | 「FastAPI 托管 SPA 构建产物，前端路由用 history 模式，如何兜底？」 |
| 智能体建议 | 用 catch-all 路由返回 index.html，静态资源单独 mount |
| 实际改动 | `app.mount("/assets", StaticFiles(...))` + `@app.get("/{full_path:path}")` 返回 `index.html` |
| 结果 | 深链接与刷新正常 |
| 证据 | （无截图，代码在私有仓库 `services/api/main.py`） |

---

## 记录 5 · 类型检查报错

| 字段 | 内容 |
|---|---|
| 日期 | 2026-12-__ |
| 场景 | `tsc -b` 报 `TS1517: Range out of order in character class` |
| 提问 | 「贴正则与报错，问：为什么 `[^\\w\\-.]` 会报这个？」 |
| 智能体建议 | 指出字符类里 `\\-` 与 `.` 的顺序问题，以及字符串里双层转义导致实际字符类为 `\w-.` |
| 实际改动 | 改为 `[^\\w.\\-]`（单层转义），构建通过 |
| 结果 | 构建恢复，CI 绿 |
| 证据 | （无截图） |

---

## 记录 6 · 云上部署清单评审

| 字段 | 内容 |
|---|---|
| 日期 | 2026-12-__ |
| 场景 | 让智能体 review `cce-deployment.yaml` |
| 提问 | 「按华为云 CCE 最佳实践 review 这份清单：探针、资源限制、Secret 使用、副本策略。」 |
| 智能体建议 | 补 readiness/liveness、加 `runAsNonRoot`、凭证改 Secret、加 HPA |
| 实际改动 | 采纳全部四条，见 `deploy/huawei/cce-deployment.yaml` |
| 结果 | 清单可提交，评审可复现 |
| 证据 | `evidence/codearts-06.png` |

---

## 汇总（填完再写）

| 指标 | 数值 |
|---|---|
| 有效会话数 | __ |
| 采纳并合入的改动 | __ 处 |
| 节省的返工时间（估） | __ 小时 |
| 未采纳的建议及原因 | 例：建议引入 LangChain 统一编排 → 未采纳，会增加依赖与不可解释路径 |

---

## 证据清单

- [ ] `evidence/codearts-01.png` 需求收敛会话
- [ ] `evidence/codearts-02.png` 技能包骨架生成
- [ ] `evidence/codearts-03.png` 打包崩溃定位
- [ ] `evidence/codearts-06.png` 部署清单 review
- [ ] `evidence/aidevspace.png` AI 开发者空间工作区
- [ ] `evidence/rds.png` RDS 实例详情（若已开通）
- [ ] `evidence/cc-client.png` CodeArts 客户端版本页
