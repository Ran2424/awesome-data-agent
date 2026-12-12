# 数据管理 · Data Management

[返回目录](../../README.md) · 主主题 1 条 · 关联 2 条

如何管理、诊断和优化数据库运行？

关注数据库运行和维护。查找生成 SQL 的语义错误归入可信性与评测。

[数据库诊断与运维 (3)](#database-operations)

<a id="database-operations"></a>

## 数据库诊断与运维

<a id="item-p57"></a>

**[D-Bot: Database Diagnosis System using Large Language Models](https://doi.org/10.14778/3675034.3675043)**

PVLDB 2024 · Paper

D-Bot 接收数据库告警，结合异常时段的运行指标和查询日志查找根因。系统先从诊断文档整理知识并登记工具，再按告警为不同领域的智能体检索相关知识与工具。各智能体用树搜索比较诊断路径，遇到多重原因时交叉复核，汇总证据、根因和处理建议形成报告。

[论文原文](https://doi.org/10.14778/3675034.3675043) · [官方代码](https://github.com/TsinghuaDatabaseGroup/DB-GPT) · [图示 · PDF 第 4 页](https://arxiv.org/pdf/2312.01454#page=4) · [P57](../papers.md#p57) · 主主题 · 数据库诊断与运维

<a id="item-p59"></a>

**[Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](https://arxiv.org/abs/2612.10222)**

arXiv 2026 · Paper

字节跳动将大数据作业诊断和分析查询分成三类检查，分别判断证据是否充分、计划是否符合约束、结果是否达到目标。运维智能体按缺失条件补查日志或修订诊断，执行后还要核验作业是否恢复。分析任务中，模型用 Pacta 描述计划，编译器检查指标口径、维度和连接是否改变统计粒度，再生成 SQL 并由系统核对结果。

[论文原文](https://arxiv.org/abs/2612.10222) · [图示 · PDF 第 5 页](https://arxiv.org/pdf/2612.10222#page=5) · [P59](../papers.md#p59) · 关联 · 数据库诊断与运维

<a id="item-o25"></a>

**[MCP Toolbox for Databases](../projects.md#o25)** · [O25 原文](https://github.com/googleapis/mcp-toolbox)

关联 · 数据库诊断与运维

MCP Toolbox 把数据库连接和工具定义集中在服务端，多个智能体可以复用同一套查询。以 PostgreSQL 为例，开发者可把酒店名称匹配规则写入 SQL，智能体只传酒店名，服务端按声明绑定参数并通过连接池执行。开发助手还可加载另一组工具，自行提交 SQL、检查查询计划或查看锁。
