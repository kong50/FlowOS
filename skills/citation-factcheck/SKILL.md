---
name: citation-factcheck
description: 审计事实性主张、数字、引语和引用，确保重要结论可追溯。
compatibility: FlowOS Agent Skills format
metadata:
  author: flowos-team
  upstream_reference: K-Dense-AI/scientific-agent-skills
  upstream_license: MIT
  upstream_url: https://github.com/K-Dense-AI/scientific-agent-skills
  implementation: FlowOS-authored-adaptation
---

# 引用与事实核查 Skill

## 目标
审计报告中的事实性主张、数字、引语和引用，使每个重要结论可追溯。

## 输入
必填：待审计文本（报告 / 论文 / 稿件），以及文中引用的依据材料（可缺失，但缺失会被降级标注）。
可选：引用格式要求（APA / GB-T 7714 / 期刊模板）、允许检索的数据库范围。
缺失处理：无原文访问权限时不猜测内容，逐条标记「未核验」；只有主张没有出处时，先输出待补来源清单，不输出结论。

## 执行步骤
1. 提取可验证主张并编号，区分事实、推断、观点和建议。
2. 为每条主张查找直接支持来源，记录 URL/DOI、标题、作者/机构、日期和访问日期。
3. 检查来源是否一手、是否过期、是否与主张范围匹配。
4. 核对数字、单位、统计口径、样本、时间窗口和上下文。
5. 标记无来源、弱来源、断章取义、来源冲突和过度概括。
6. 给出修订建议及核验状态，不替用户静默改写争议事实。

## 交付物
主张—证据矩阵、引用完整性报告、冲突清单、修订建议和未解决问题。

## 安全边界
不能访问原文时必须标记“未核验”；不得补造书目信息或把搜索摘要当作全文证据。

