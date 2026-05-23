# 简历描述：电商运营 SQL Insight Agent

**项目概述**：构建自然语言到 SQL 的数据分析 Agent，支持业务问题解析、SQL 计划生成、只读安全校验、SQL 执行和 Markdown 洞察报告输出。

**技术栈**：Python、SQLite、NL2SQL、SQL Safety Guardrails、Markdown Reporting、Agent Workflow

**建议写法**：

- 设计 Schema Agent、Planner Agent、Safety Validator、Executor Agent 与 Reporter Agent，完成自然语言业务问题到 SQL 洞察报告的端到端链路。
- 实现只读 SQL 安全校验，覆盖单语句限制、危险关键字拦截和表白名单校验，降低 NL2SQL 在企业数据环境中的误操作风险。
- 基于内置订单、商品、客户数据集支持月度收入、商品排行、退款率、客户贡献和日订单量分析，可扩展接入 LLM SQL 生成、自修复与可视化图表。
