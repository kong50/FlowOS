---
name: literature-review
description: 围绕研究问题组织文献检索、筛选、证据综合和研究空白分析。
compatibility: FlowOS Agent Skills format
metadata:
  author: flowos-team
  upstream_reference: K-Dense-AI/scientific-agent-skills
  upstream_license: MIT
  upstream_url: https://github.com/K-Dense-AI/scientific-agent-skills
  implementation: FlowOS-authored-adaptation
---

# 学术文献综述 Skill

## 目标
将研究主题转化为可复核的文献检索、筛选、证据综合和研究空白分析。

## 输入
研究问题、学科范围、年份区间、语言、纳入/排除标准、可访问数据库和引用格式。

## 执行步骤
1. 将主题拆成概念、同义词、边界条件和可检索子问题。
2. 输出数据库检索式、检索日期、字段和筛选标准。
3. 对每条记录保留题名、作者、年份、DOI/URL、来源数据库及访问状态。
4. 按预设标准筛选；记录排除理由，避免只选择支持预设结论的文献。
5. 建立证据矩阵：研究问题、方法、样本、主要发现、局限、可比性。
6. 综合共识、分歧、方法差异和证据缺口；对未读全文的资料明确标记。
7. 生成带引用锚点的综述草稿和待核验清单。

## 交付物
检索协议、筛选日志、文献证据矩阵、主题综合、研究空白和参考文献表。

## 安全边界
不得伪造 DOI、作者、期刊、引用或研究结果；数据库不可访问时明确说明，不得假装已检索。

