# Awesome Data Agent

**Data Agents · SQL Agents · Text-to-SQL · Agentic Analytics**

从自然语言提问到可核对的分析结果，数据智能体如何选表、理解指标、执行查询并验证答案？这里按研究问题整理中英文原始资料，配有中文摘要、实现说明和来源链接。

**187 条资料**　最近核对 2026-12-13　[领域入门](#领域入门) · [系统案例](docs/systems.md) · [提交资料](CONTRIBUTING.md)

[学术论文](docs/papers.md) | [报告与文档](docs/reports.md) | [开源项目](docs/projects.md) | [数据集与评测](docs/benchmarks.md) | [学习与检索资源](docs/resources.md)
:---: | :---: | :---: | :---: | :---:
86 | 23 | 34 | 26 | 18

## 从一个问题开始

**怎样在相似的表中选对数据？**

[LinkAlign 论文](docs/papers.md#p16) → [选库与字段匹配代码](docs/projects.md#o15) → [Uber 如何让用户确认候选表](docs/reports.md#i24)

**怎样让智能体理解业务口径？**

[OpenAI 如何追溯建表代码](docs/reports.md#i11) → [WrenAI 语义模型](docs/projects.md#o02) → [DoorDash 如何核验指标](docs/reports.md#i15)

**SQL 能运行，答案就对吗？**

[DiagSQL 错误诊断](docs/papers.md#p66) → [诊断与改写代码](docs/projects.md#o36) → [BIRD-INTERACT 交互评测](docs/benchmarks.md#b07)

## 研究主题

按资料讨论的问题浏览。同一条资料在一个主题内只计一次，跨主题会分别计数。

| 主题 | 研究问题 | 主主题 | 关联 |
|---|---|---:|---:|
| [数据理解与知识对齐](docs/topics/understanding.md) · Data Understanding & Grounding | 如何找到相关数据，理解字段取值和业务指标？ | 32 | 40 |
| [查询生成与结构化推理](docs/topics/query-generation.md) · Query Generation & Reasoning | 如何将用户需求转化为查询或计算逻辑？ | 45 | 49 |
| [自主执行与数据分析](docs/topics/agentic-analytics.md) · Agentic Execution & Analytics | 如何根据反馈安排下一步，完成查询与分析？ | 59 | 36 |
| [可信性与评测](docs/topics/reliability.md) · Reliability & Evaluation | 如何验证结果、识别错误、遵守约束并衡量表现？ | 24 | 58 |

## 扩展领域

| 主题 | 研究问题 | 主主题 | 关联 |
|---|---|---:|---:|
| [数据准备](docs/topics/preparation.md) · Data Preparation | 如何把原始资料转换为可用数据？ | 3 | 7 |
| [数据管理](docs/topics/management.md) · Data Management | 如何管理、诊断和优化数据库运行？ | 1 | 2 |

[系统与工业实践](docs/systems.md) · 53 条资料

## 领域入门

- [A Survey on Employing Large Language Models for Text-to-SQL Tasks](docs/papers.md#p47)
- [Text-to-SQL in the Era of Large Language Models: A Survey of Reasoning-Centric and Efficiency-Centric Approaches](docs/papers.md#p48)
- [A Survey of Data Agents: Emerging Paradigm or Overstated Hype?](docs/papers.md#p83)
- [Data Agents: Levels, State of the Art, and Open Problems](docs/papers.md#p84)
- [Awesome Data Agent Papers](docs/resources.md#w06)
- [Analytics Agent Articles](docs/resources.md#w09)
- [The Data Engineering Handbook](docs/resources.md#w15)
- [Awesome Text2SQL](docs/resources.md#w16)
- [Awesome-LLM-based-Text2SQL](docs/resources.md#w17)
- [Awesome Data Agents](docs/resources.md#w18)

## 按数据任务浏览

[数据管理 (13)](docs/tasks/management.md) · [数据准备 (15)](docs/tasks/preparation.md) · [数据查询 (145)](docs/tasks/querying.md) · [数据分析 (53)](docs/tasks/analysis.md)

同一条资料可以涉及多个任务。论文年份以所列版本为准，项目说明对应链接中的代码版本。

## 参与维护

欢迎[提交新资料或纠错](CONTRIBUTING.md)。每项资料在 [data](data/) 中维护一次，首页与各索引从同一份记录生成。收录不代表推荐或独立复现实验。
