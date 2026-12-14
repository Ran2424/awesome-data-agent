<a id="top"></a>

# 数据管理 · Data Management

[返回目录](../../README.md) · 共 5 条 · 主主题 3 条 · 关联 2 条

> **如何管理、诊断和优化数据库运行？**
>
> 关注数据库运行和维护。查找生成 SQL 的语义错误归入可信性与评测。

[数据库诊断、优化与运维 (5)](#database-operations)

<a id="database-operations"></a>

## 数据库诊断、优化与运维 · Database Diagnosis, Optimization & Operations

如何结合运行指标和查询日志定位故障、调整配置或优化执行？

<a id="item-p57"></a>

**[D-Bot: Database Diagnosis System using Large Language Models](../papers.md#p57)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p57) · Paper

D-Bot 接收数据库告警，结合异常时段的运行指标和查询日志查找根因。系统先从诊断文档整理知识并登记工具，再按告警为不同领域的智能体检索相关知识与工具。各智能体用树搜索比较诊断路径，遇到多重原因时交叉复核，汇总证据、根因和处理建议形成报告。

[![D-Bot: Database Diagnosis System using Large Language Models · 图 3](../../assets/papers/P57_fig3.png)](https://arxiv.org/pdf/2312.01454#page=4)

> **读图**　图 3 左侧准备文档和工具，中间按告警选择诊断路径。右侧的多位专家在汇总报告前交叉核对各自找到的原因。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3675034.3675043) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/DB-GPT) · 主主题 · [数据库诊断、优化与运维](#database-operations)

---

<a id="item-p105"></a>

**[Automatic Database Configuration Debugging using Retrieval-Augmented Language Models](../papers.md#p105)**

**SIGMOD 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p105) · Paper

Andromeda 面向数据库配置故障诊断。系统离线索引历史问题和数据库手册，在线根据用户描述检索相关材料，结合目标数据库的异常运行指标，推断可能需要调整的参数及取值。作者分别考察推荐参数与参考答案的重合程度，以及应用配置后实际解决问题的比例。

[![Automatic Database Configuration Debugging using Retrieval-Augmented Language Models · 图 3](../../assets/papers/P105_fig3.png)](https://arxiv.org/pdf/2412.07548#page=4)

> **读图**　图 3　下半部分将历史问答和手册编码入库。上半部分汇合文档检索和运行指标分析结果，由推理模块给出配置建议。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709663) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/Andromeda) · 主主题 · [数据库诊断、优化与运维](#database-operations)

---

<a id="item-p126"></a>

**[GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization](../papers.md#p126)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p126) · Paper

数据库有数百个配置参数，逐次运行工作负载寻找合适的取值组合代价高。GPTuner 用语言模型从手册和网页提取推荐值、上下界与特殊取值，再按目标负载筛选参数。优化器先在少量候选值上试运行，再沿用已经学到的性能模型，在更细的范围内搜索，以实际吞吐量或延迟选择配置。

[![GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization · 图 3](../../assets/papers/P126_fig3.png)](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf#page=5)

> **读图**　图 3　上方将手册和网页中的参数建议整理为结构化记录，右侧按负载筛选参数并限定取值范围。左下方的优化器先粗搜再细搜，把实测表现最好的参数组合返回给用户。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/SolidLao/GPTuner) · 主主题 · [数据库诊断、优化与运维](#database-operations)

---

<a id="item-p59"></a>

**[Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](../papers.md#p59)**

**arXiv 2026** · Paper

字节跳动以版本化领域知识定义证据、计划和结果三类契约，分别检查诊断依据是否充分、分析计划是否合法以及任务是否真正完成。系统按检查结果补取证据或修订计划，必要时由人授权操作；分析任务中，模型使用 Pacta 领域语言表达计划，编译器依据受信任的指标、维度和统计粒度定义确定性生成 SQL，最终以结果条件判断任务是否完成。

[![Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes · 图 1](../../assets/papers/P59_fig1.png)](https://arxiv.org/pdf/2612.10222#page=5)

> **读图**　图 1 中的检查状态决定下一步是补充证据、修改计划还是结束。虚线回路标出了允许重试的位置。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.10222) · 关联 · [数据库诊断、优化与运维](#database-operations)

---

<a id="item-o25"></a>

**[MCP Toolbox for Databases](../projects.md#o25)**

项目

MCP Toolbox 把数据库连接和工具定义集中在服务端，多个智能体可以复用同一套查询。以 PostgreSQL 为例，开发者可把酒店名称匹配规则写入 SQL，智能体只传酒店名，服务端按声明绑定参数并通过连接池执行。开发助手还可加载另一组工具，自行提交 SQL、检查查询计划或查看锁。

[![MCP Toolbox for Databases · 核心图](../../assets/projects/O25.png)](https://github.com/googleapis/mcp-toolbox/blob/5224f42ed68e70309192d64c98d890af16bf8454/docs/en/documentation/introduction/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/googleapis/mcp-toolbox) · 关联 · [数据库诊断、优化与运维](#database-operations)

[↑ 返回主题导航](#top)
