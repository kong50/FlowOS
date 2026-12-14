---
name: knowledge-vault
description: 将主题描述和资料整理为可维护、可链接、可导出的知识库。
compatibility: FlowOS Agent Skills format
metadata:
  author: flowos-team
  upstream_reference: obsidianmd/obsidian-skills
  upstream_license: MIT
  upstream_url: https://github.com/obsidianmd/obsidian-skills
  implementation: FlowOS-authored-adaptation
---

# 知识库与 Markdown Vault Skill

## 目标
把用户的主题描述、文件和研究材料组织成长期可维护、可链接、可导出的知识库。

## 输入
必填：主题描述（这个知识库覆盖什么、给谁看），以及至少一份资料或明确的信息来源清单。
可选：已有目录结构、标签体系、导出格式偏好、更新频率。
缺失处理：只有主题没有资料时，先输出「知识库骨架 + 待补资料清单」，不得用泛泛常识填充笔记。

## 执行步骤
1. 澄清知识库目标、受众、边界、来源类型和更新频率。
2. 对输入资料登记来源、作者、日期、许可、主题和访问状态。
3. 抽取实体、概念、定义、主张、证据和相互关系。
4. 设计目录、标签、索引页、主题页和双向链接；避免重复笔记。
5. 生成 Markdown 文档、JSON 元数据和可选 Canvas/关系图结构。
6. 对每条关键知识保留原始来源锚点、摘录范围和核验状态。
7. 输出缺口、冲突、过期知识和下一轮维护任务。

## 交付物
知识库目录树、README 索引、主题笔记、来源台账、标签规范和关系图数据。

## 安全边界
遵守原始资料版权和数据库访问规则；不把受版权保护的全文批量复制进知识库。仅存储必要摘要、短摘录和指向原文的链接。

