# 开源许可证说明

这份文件回答三个问题：**你可以拿这个仓库做什么、不可以做什么、里面第三方的东西各是什么许可。**

一句话结论：**生态层（技能包、文档、部署清单、脚本）是 MIT，拿去用、改、商用都行，保留版权声明即可；执行引擎不开源，只以编译产物分发。**

---

## 1. 许可构成

| 内容 | 位置 | 许可证 |
|---|---|---|
| 技能包（14 个 `SKILL.md`） | `skills/` | MIT |
| 文档、参赛材料、设计规范 | `docs/` | MIT |
| 华为云部署清单、SQL、脚本 | `deploy/huawei/` | MIT |
| 校验与自检脚本 | `scripts/` | MIT |
| 示例、社区模板、CI 配置 | `examples/`、`community/`、`.github/` | MIT |
| **执行引擎、规划器、数据层、前端核心实现** | 不在本仓库 | 保留所有权利（All rights reserved） |
| 桌面版二进制 | Release 附件 | 见 [NOTICE.md](../NOTICE.md) 第三节 |

边界文档：[NOTICE.md](../NOTICE.md)（比这张表更细，含「为什么这样切」）。

---

## 2. MIT 许可的完整条款

正文以仓库根目录 [LICENSE](../LICENSE) 为准（`Copyright (c) 2026 FlowOS Contributors`）。原文很短，抄录如下：

```text
MIT License

Copyright (c) 2026 FlowOS Contributors

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 3. 中文释义（非法律文本，仅供理解）

### 你可以

| 权利 | 说明 |
|---|---|
| ✅ 商业使用 | 拿技能包和部署清单去做收费产品、内部系统，不需要付费、不需要授权 |
| ✅ 修改 | 改成你的行业版本、删掉不需要的部分 |
| ✅ 分发 | 原样或改过之后再发出去（含打包进你自己的产品） |
| ✅ 私有使用 | 改了不必公开，不必回馈上游 |
| ✅ 再许可 | 你的衍生作品可以换成 Apache-2.0、闭源等任何许可 |

### 你必须

| 义务 | 说明 |
|---|---|
| 📄 保留版权与许可声明 | 分发时带上 MIT 全文或指向它的链接，别把 `LICENSE` 删了还说是你写的 |
| 📄 保留 NOTICE 的范围说明 | 如果你再分发的是本仓库内容，别把「引擎闭源」这段抹掉，否则等于误导下游 |

### 你不需要

| 无义务 | 说明 |
|---|---|
| ❌ 开源你的修改 | MIT 不要求回馈 |
| ❌ 使用同一许可证 | 没有 copyleft |
| ❌ 提供源码（对二进制分发而言） | 但**本仓库的 MIT 部分**若你分发的是源码形态，源码本身就是它 |

### 免责

软件按「原样」提供，不提供任何明示或暗示担保。作者不对使用本软件造成的任何损失负责——包括但不限于你把一份未经审批的成果直接发给了客户。

---

## 4. 三条容易误解的边界

1. **「仓库是 MIT」不等于「产品是 MIT」。** 你拿到的是技能包与文档，不是引擎。引擎只在 exe 里，反向工程、反编译、拆解提取逻辑用于衍生作品都是不允许的（[NOTICE.md](../NOTICE.md) 第三节）。
2. **技能包的「方法论参考」不是复制。** 部分技能包在方法论层面参考了公开的 agent-skills 实践，出处在各自 `SKILL.md` 的 `metadata.upstream_reference` 标注，未复制他人代码或受版权保护的文本。
3. **改名再发要换品牌。** MIT 给你代码权利，不给商标权利。"FlowOS" 名称与标识见 [TRADEMARK.md](../TRADEMARK.md)。

---

## 5. 第三方依赖许可证

容器镜像内实际安装的依赖（以 [`deploy/huawei/requirements-cloud.txt`](../deploy/huawei/requirements-cloud.txt) 为准），全部为宽松许可，可商用：

| 依赖 | 版本 | 许可证 |
|---|---|---|
| FastAPI | 0.109.0 | MIT |
| Uvicorn | 0.27.0 | BSD-3-Clause |
| Pydantic | 2.5.3 | MIT |
| python-multipart | 0.0.6 | Apache-2.0 |
| PyYAML | 6.0.1 | MIT |
| PyMySQL | 1.1.0 | MIT |
| cryptography | 42.0.5 | Apache-2.0 OR BSD-3-Clause |
| SQLAlchemy | 2.0.25 | MIT |
| redis-py | 5.0.1 | MIT |
| pypdf | 4.0.1 | BSD-3-Clause |
| python-docx | 1.1.0 | MIT |
| openpyxl | 3.1.2 | MIT |
| python-pptx | 0.6.23 | MIT |
| psutil | 5.9.8 | BSD-3-Clause |
| httpx | 0.26.0 | BSD-3-Clause |

基础镜像 `python:3.11-slim` 内含 Debian 系统包与 Python 标准库（PSF License），其许可随镜像分发。

> 版本与许可证以各项目发布页为准；本表随 `requirements-cloud.txt` 变更同步更新。仓库**不**内置第三方许可证全文副本——它们随依赖包本身分发（`pip show -f <pkg>` 可查 `dist-info` 里的 LICENSE），另存一份只会过期。

桌面版 exe 内的第三方组件由发布者打包，使用者无需单独处理其许可。

---

## 6. 商标

- "FlowOS"、FlowOS 标识归本项目所有者，使用规则见 [TRADEMARK.md](../TRADEMARK.md)。
- 「华为云」「CodeArts」「盘古」「RDS」「DCS」「OBS」「SWR」「CCE」是华为技术有限公司的商标或注册商标。
- 本项目与华为技术有限公司无隶属关系，未获其背书；文中提及这些名称仅用于说明技术集成方式。
- 其他商标归各自所有者所有。

---

## 7. 贡献授权

向本仓库提交 PR 即表示你同意：

- 你的贡献以 **MIT** 许可授权给本项目及所有下游使用者（inbound = outbound，不额外签 CLA）；
- 贡献为原创，或你已获得足以按 MIT 再许可的授权；
- 提交前通过 `python scripts/validate_skills.py` 与 CI。

贡献流程见 [CONTRIBUTING.md](../CONTRIBUTING.md)，行为准则见 [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md)。

---

## 8. 联系方式

| 渠道 | 地址 |
|---|---|
| 仓库 | https://github.com/kong50/FlowOS |
| 缺陷与功能请求 | https://github.com/kong50/FlowOS/issues |
| 讨论 | https://github.com/kong50/FlowOS/discussions |
| 安全问题 | 见 [SECURITY.md](../SECURITY.md)（不要开公开 Issue 报漏洞） |

许可证疑问也可直接开 Issue，标题带 `[license]`。
