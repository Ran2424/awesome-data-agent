<a id="top"></a>

# <img src="../../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 自主执行与数据分析 · Agentic Execution & Analytics

[返回目录](../../README.md) · 共 117 条 · 主主题 74 条 · 关联 43 条

> **智能体如何规划任务、调用工具、探索数据，并根据中间结果调整分析步骤？**
>
> 前四个方向解释智能体如何规划、探索、交互与复用经验，后三个方向按业务分析、多源分析与建模组织。实际执行中各环节可以反复交替。

[任务规划与智能体编排 (30)](#orchestration) · [工具调用与数据探索 (37)](#exploration) · [多轮交互与需求澄清 (20)](#interaction) · [记忆、技能与持续学习 (16)](#memory) · [业务数据分析与可视化 (44)](#analytics) · [多源与混合数据分析 (19)](#multi-source) · [自动化数据科学与建模 (16)](#data-science)

<a id="orchestration"></a>

## 任务规划与智能体编排 · Task Planning & Agent Orchestration

如何拆解目标、分配工作，并根据反馈决定下一步行动？

<a id="item-p31"></a>

**[MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL](../papers.md#p31)**

**ICML 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p31) · Paper

面对涉及多表连接和子查询的问题，MARS-SQL 用三个智能体分担表列筛选、SQL 生成和候选验证。生成智能体通过多轮强化学习，学会执行中间查询并依据返回值或错误调整下一步。验证智能体读入问题和完整交互轨迹，按判为正确的平均概率排序，返回得分最高的轨迹中的 SQL。

[![MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL · 图 2](../../assets/papers/P31_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yang26dh/yang26dh.pdf#page=3)

> **读图**　图 2 中，生成智能体与数据库的多轮交互形成多条轨迹。验证智能体比较完整轨迹，再从得分最高的一条取出 SQL。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/yang26dh.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/YangHaolin0526/MARS-SQL) · 主主题 · [任务规划与智能体编排](#orchestration) · [工具调用与数据探索](#exploration)

---

<a id="item-p32"></a>

**[Beyond Static Pipelines: Learning Dynamic Workflows for Text-to-SQL](../papers.md#p32)**

**ICML 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p32) · Paper

SquRL 针对固定 Text-to-SQL 工作流难以同时适应简单、复杂及分布外问题的限制，训练模型在推理时从候选方法组件中动态构建工作流。作者设计规则奖励，并在每轮训练中随机屏蔽部分候选组件，鼓励模型探索不同组合，同时利用伪奖励提高训练效率。实验比较动态构建与固定工作流在常规、复杂和分布外问题上的表现。

[![Beyond Static Pipelines: Learning Dynamic Workflows for Text-to-SQL · 图 2](../../assets/papers/P32_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wang26eg/wang26eg.pdf#page=5)

> **读图**　图 2 上方以固定流程为参照。下方的策略可以为不同问题选用不同组件，因此简单问题可以省去部分计算步骤。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/wang26eg.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/LLM-Cube/SquRL) · 主主题 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p33"></a>

**[When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL](../papers.md#p33)**

**EMNLP 2026** · Paper

交互式查询中的业务阈值、字段含义和用户意图散落在不同来源，过早提交 SQL 会把有限的交互预算花在反复试错上。PASCAL 根据缺失信息的需求程度和获取成本，先提供数据库结构、检索知识库，再向用户确认剩余歧义。重复报错会触发换源或追问，后续问题可复用上一阶段的证据和成功查询。

[![When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL · 图 2](../../assets/papers/P33_fig2.png)](https://aclanthology.org/2026.emnlp-main.465.pdf#page=4)

> **读图**　图 2 中，控制器既决定下一步从哪里取证，也保留成功的查询。用户追问时，已有查询可成为新一轮的起点。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.465/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/authurlord/PASCAL_Release) · 主主题 · [任务规划与智能体编排](#orchestration) · [工具调用与数据探索](#exploration) · [多轮交互与需求澄清](#interaction)

---

<a id="item-p56"></a>

**[MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL](../papers.md#p56)**

**COLING 2025** · Paper

复杂问题涉及多步计算，过长的数据库模式还会把无关列带入 SQL。MAC-SQL 在模式过长时先筛选相关表和字段，再把问题拆成子问题，逐步合成查询。修正智能体调用 SQLite 检查查询并根据反馈改写错误 SQL。作者还用三个角色的指令样本微调 Code Llama，得到 SQL-Llama。

[![MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL · 图 2](../../assets/papers/P56_fig2.png)](https://aclanthology.org/2025.coling-main.36.pdf#page=2)

> **读图**　图 2 中，Selector 控制输入规模，Decomposer 组合子查询，Refiner 再利用数据库反馈改写生成结果。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.coling-main.36/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/wbbeyourself/MAC-SQL) · 主主题 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p64"></a>

**[Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL](../papers.md#p64)**

**arXiv 2026** · Paper

把问题拆成子问题再组合 SQL，能否提高查询准确率？作者固定数据库、表结构上下文和最终验证流程，比较直接生成、选择性分解和默认分解。试验中，分解解决了部分直接生成失败的问题，也引入了新错误，整体准确率未显著提高，推理耗时增加。

[![Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL · 图 1](../../assets/papers/P64_fig1.png)](https://arxiv.org/pdf/2611.38183#page=3)

> **读图**　图 1 的两条路径从相同上下文出发，在验证前重新汇合。这样可把中间是否拆分问题作为比较重点。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.38183) · 主主题 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p120"></a>

**[KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes](../papers.md#p120)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p120) · Paper

KramaBench 从六个领域的 24 个数据源收集约 1,700 份文件，设计了 104 道需要跨文件查找、清洗、整合和分析的题目。研究者为每题独立复现解法，从参考流程中提取必要操作，再把这些操作改写成可单独作答的子题。评测分别检查最终答案、生成流程对必要操作的覆盖率，以及给定子题时的实现能力，并对比自行找文件与直接提供相关文件两种条件。

[![KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes · 图 3](../../assets/papers/P120_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7132f7446c0d61726c523a1af7a6a74-Paper-Conference.pdf#page=5)

> **读图**　图 3　完整任务的答案与参考答案比对，生成流程按必要操作的覆盖率评价。将这些操作拆成独立子题再测，可以检查系统能否实现指定步骤。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/Kramabench) · 主主题 · [任务规划与智能体编排](#orchestration) · [多源与混合数据分析](#multi-source)

---

<a id="item-i26"></a>

**[Building effective agents](../reports.md#i26)**

报告 · Anthropic

Anthropic 用“谁决定下一步”区分工作流和自主智能体。即使由模型临时拆分子任务，只要分派、执行和汇总的顺序由代码规定，仍属于工作流。当任务的步骤和轮数难以预知时，智能体可根据工具返回值或代码执行结果选择下一步，遇阻时请求人工判断，并通过迭代上限控制成本。

[![Building effective agents · 核心图](../../assets/reports/I26.png)](https://assets.claude.com/ecba32d35b19d94e892c3c89c3bf59b130e25eb0.png)

[![](../../assets/icons/file.svg) 报告原文](https://www.anthropic.com/engineering/building-effective-agents) · 主主题 · [任务规划与智能体编排](#orchestration)

---

<a id="item-o27"></a>

**[SquRL](../projects.md#o27)**

项目

SquRL 训练小型语言模型按问题和数据库模式编排 Text-to-SQL 工作流。模型可以从不同方案中选取解析、生成和优化组件，组合出适合当前问题的流程。训练时先用问题与工作流配对做监督微调，再结合组件列表的格式分和 Squrve 后端的评测分更新策略。推理时，Squrve 的 ForkGatherAgent 探索多条候选流程，由选择器选出最终 SQL。

[![SquRL · 核心图](../../assets/projects/O27.png)](https://raw.githubusercontent.com/Satissss/SquRL/8659dbfa3dba990512f423771f92b81fe2514333/assets/overview.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Satissss/SquRL) · 主主题 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p13"></a>

**[Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](../papers.md#p13)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p13) · Paper

Spider 2.0 让模型在真实项目环境中完成企业数据库任务。模型需要查阅库表元数据、SQL 方言文档和项目代码，执行一条或多条查询，并根据运行结果修改代码。作者用 632 个任务评测了这一过程。

[![Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows · 图 1](../../assets/papers/P13_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/46c10f6c8ea5aa6f267bcdabcb123f97-Paper-Conference.pdf#page=2)

> **读图**　图 1 把方言文档和项目代码放在查询环境里。模型可在执行过程中继续查阅这些材料，修正下一条语句。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · 关联 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p43"></a>

**[DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing](../papers.md#p43)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p43) · Paper

从长合同中一次提取多类条款容易遗漏内容。DocETL 接收用户用 YAML 描述的处理流程，智能体可按条款类型拆分抽取任务，或将长文分块、补入邻近上下文再汇总。系统为任务生成检查标准，在样本文档上比较候选方案，选出用于处理整批文档的流程。

[![DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing · 图 1](../../assets/papers/P43_fig1.png)](https://arxiv.org/pdf/2410.12189#page=2)

> **读图**　图 1 以按人汇总违规记录为例。优化器可以拆开抽取任务，也可以分块处理文档，随后继续评估新生成的操作。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3746405.3746426) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ucbepic/docetl) · 关联 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p44"></a>

**[AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework](../papers.md#p44)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p44) · Paper

用户问哪个国家二月获得的奖牌最多，表里却只在选手姓名旁标出国家代码，日期和奖牌数也可能格式不一。AutoPrep 先把问题写成类似 SQL 的分析草稿，逐个子句确定要派生、规范化或保留哪些列。不同智能体分工编写和执行 Python 代码，依据报错修正程序，再把处理后的表交给问答模型。

[![AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework · 图 4](../../assets/papers/P44_fig4.png)](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf#page=6)

> **读图**　图 4 的奖牌统计需要按国家和月份分组。流程先从姓名旁提取国家代码，并统一日期和计数格式，再把表交给分析器。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/AutoPrep) · 关联 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p57"></a>

**[D-Bot: Database Diagnosis System using Large Language Models](../papers.md#p57)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p57) · Paper

D-Bot 接收数据库告警，结合异常时段的运行指标和查询日志查找根因。系统先从诊断文档整理知识并登记工具，再按告警为不同领域的智能体检索相关知识与工具。各智能体用树搜索比较诊断路径，遇到多重原因时交叉复核，汇总证据、根因和处理建议形成报告。

[![D-Bot: Database Diagnosis System using Large Language Models · 图 3](../../assets/papers/P57_fig3.png)](https://arxiv.org/pdf/2312.01454#page=4)

> **读图**　图 3 左侧准备文档和工具，中间按告警选择诊断路径。右侧的多位专家在汇总报告前交叉核对各自找到的原因。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3675034.3675043) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/DB-GPT) · 关联 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p59"></a>

**[Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](../papers.md#p59)**

**arXiv 2026** · Paper

字节跳动以版本化领域知识定义证据、计划和结果三类契约，分别检查诊断依据是否充分、分析计划是否合法以及任务是否真正完成。系统按检查结果补取证据或修订计划，必要时由人授权操作；分析任务中，模型使用 Pacta 领域语言表达计划，编译器依据受信任的指标、维度和统计粒度定义确定性生成 SQL，最终以结果条件判断任务是否完成。

[![Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes · 图 1](../../assets/papers/P59_fig1.png)](https://arxiv.org/pdf/2612.10222#page=5)

> **读图**　图 1 中的检查状态决定下一步是补充证据、修改计划还是结束。虚线回路标出了允许重试的位置。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.10222) · 关联 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p83"></a>

**[A Survey of Data Agents: Emerging Paradigm or Overstated Hype?](../papers.md#p83)**

**arXiv 2026** · Paper

这篇综述借鉴自动驾驶的分级思路，按人和智能体承担的决策、执行与监督责任，将数据智能体从 L0 人工操作到 L5 完全自主分成六级。作者梳理数据管理、准备和分析中的专用及综合系统，重点讨论 L2 的既定流程执行如何迈向 L3 的自主流程编排，并展望更主动、能提出新方法的数据智能体。

[![A Survey of Data Agents: Emerging Paradigm or Overstated Hype? · 图 1](../../assets/papers/P83_fig1.png)](https://arxiv.org/pdf/2510.23587#page=1)

> **读图**　图 1 中间按决策与执行职责划分等级。向上对照数据任务、向下对照模型和数据源，可区分任务类型与自主程度。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2510.23587) · 关联 · [任务规划与智能体编排](#orchestration)

---

<a id="item-p84"></a>

**[Data Agents: Levels, State of the Art, and Open Problems](../papers.md#p84)**

**SIGMOD 2026** · Paper

这篇教程按谁决定目标、安排步骤和承担监督责任，将数据智能体的自主性划分为 L0 至 L5。作者用数据库诊断、数据准备、查询和报告生成等案例，说明系统如何从提供建议发展到执行人工设计的流程，再到尝试在人类监督下自行规划。主动发现任务的 L4 和能提出并验证新方法的 L5 属于作者展望的研究方向。

[![Data Agents: Levels, State of the Art, and Open Problems · 图 1](../../assets/papers/P84_fig1.png)](https://arxiv.org/pdf/2602.04261#page=1)

> **读图**　图 1 沿自主等级排列不同任务中的人机分工。横向比较同一任务，可以追踪人从设计步骤到监督执行的角色变化。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2602.04261) · 关联 · [任务规划与智能体编排](#orchestration)

---

<a id="item-i24"></a>

**[QueryGPT – Natural Language to SQL Using Generative AI](../reports.md#i24)**

报告 · Uber

随着 QueryGPT 收录的表和 SQL 示例增多，Uber 发现，直接用用户问题检索相似表结构和示例时，生成的 SQL 准确率下降。团队改为先按业务意图缩小检索范围，再让用户确认候选表，最后裁去宽表中的无关字段。评测时，团队还用人工核定的意图和表替换系统的选择，检查在输入正确的条件下，生成器仍会犯哪些错。

[![QueryGPT – Natural Language to SQL Using Generative AI · 核心图](../../assets/reports/I24.png)](https://tb-static.uber.com/prod/udam-assets/5ea07979-5144-470c-917e-21e634154bdd.png)

[![](../../assets/icons/file.svg) 报告原文](https://www.uber.com/us/en/blog/query-gpt/) · 关联 · [任务规划与智能体编排](#orchestration) · [多轮交互与需求澄清](#interaction)

---

<a id="item-i25"></a>

**[Creating AI agent solutions for warehouse data access and security](../reports.md#i25)**

报告 · Meta

跨团队探索数据时，用户往往只需查看少量记录，按团队角色审批却难以判断这次访问的用途。Meta 让使用方智能体结合近期活动、个人资料和查询形式推断任务，所有方智能体据此查阅表列说明与操作规程，给出预览决定及理由。系统按每日访问额度和风险规则约束预览，并用历史请求做每日回归评测。

[![Creating AI agent solutions for warehouse data access and security · 核心图](../../assets/reports/I25.png)](https://engineering.fb.com/wp-content/uploads/2025/07/image12.png)

[![](../../assets/icons/file.svg) 报告原文](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/) · 关联 · [任务规划与智能体编排](#orchestration)

---

<a id="item-b06"></a>

**[Spider 2.0](../benchmarks.md#b06)**

评测 · [提出论文 · ICLR 2025](../papers.md#p13) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p13)

Spider 2.0 把企业查数问题放进包含真实数据库、项目代码和文档的工作环境。智能体需要找到相关字段、辨认 SQL 方言，并通过一次或多次查询交付结果。不同赛道使用的数据库和工具环境不同。

[![](../../assets/icons/file.svg) 评测来源](https://spider2-sql.github.io/) · 关联 · [任务规划与智能体编排](#orchestration)

**同页相关资料**

- [Can AI Agents Answer Your Data Questions? A Benchmark for Data Agents](#item-p15) · EMNLP 2026
- [AgentSM: Semantic Memory for Agentic Text-to-SQL](#item-p42) · arXiv 2026
- [DataLab: A Unified Platform for LLM-Powered Business Intelligence](#item-p51) · ICDE 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p51)
- [Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs](#item-p52) · arXiv 2026
- [QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report)](#item-p74) · arXiv 2026
- [PExA: Parallel Exploration Agent for Complex Text-to-SQL](#item-p77) · ACL 2026
- [AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML](#item-p102) · ICML 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p102)
- [nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow](#item-p121) · ACL 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p121)
- [EvoDS: Self-Evolving Autonomous Data Science Agent with Skill Learning and Context Management](#item-p124) · KDD 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p124)
- [Agentic data science with the Data Agent Kit](#item-i17) · Google Cloud
- [DB-GPT](#item-o01)
- [MARS-SQL](#item-o16)

[↑ 返回主题导航](#top)

<a id="exploration"></a>

## 工具调用与数据探索 · Tool Use & Data Exploration

如何通过试探查询、代码或 API 调用查明数据结构与实际内容？

<a id="item-p28"></a>

**[SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes](../papers.md#p28)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p28) · Paper

仅看表结构，模型很难判断问题中的名称对应哪一列、库里如何拼写。SDE-SQL 先执行辅助 SQL，分别试查目标列和单个条件，再检查多条件组合，依据返回数据生成查询。若查询能执行却返回空集，模型会拆开子查询定位问题，再试查替代条件并修订 SQL。

[![SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes · 图 1](../../assets/papers/P28_fig1.png)](https://aclanthology.org/2026.acl-long.116.pdf#page=2)

> **读图**　图 1 的两轮辅助查询先核实单项条件，再检查组合条件。执行状态决定接下来要修复报错还是排查空结果。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.116/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Lancelot-Xie/SDE-SQL) · 主主题 · [工具调用与数据探索](#exploration)

---

<a id="item-p29"></a>

**[SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL](../papers.md#p29)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p29) · Paper

当问题中的名称与库内取值不同，或连接多个表时遇到同名列，SQL-TRAIL 会先执行试探性查询，再根据返回值或报错修改 SQL。作者用教师模型的多轮示范训练小模型调用数据库，再用强化学习同时奖励最终执行结果正确和在题目难度允许的轮次内完成查询。

[![SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL · 图 2](../../assets/papers/P29_fig2.png)](https://aclanthology.org/2026.acl-long.1677.pdf#page=4)

> **读图**　图 2 的例子先查询部门名称，随后遇到同名列报错。模型据此修正连接时的列引用，下方给出学习这些操作的训练过程。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1677/) · 主主题 · [工具调用与数据探索](#exploration)

---

<a id="item-p49"></a>

**[Holmes-SQL: Benchmarking LLM Agents on Evidence-Aware Investigative Reasoning over Structured Databases](../papers.md#p49)**

**EMNLP 2026** · Paper

Holmes-SQL 用虚构案件测试智能体能否根据已有线索决定下一步查什么，并权衡不同记录的证明力。智能体只拿到案情片段和表结构，需要多轮执行 SQL，还原现场、确认受害者和嫌疑人，最后提交作案者编号。评测分别记录查询错误、证据召回、案件解答和误指无辜者的情况。

[![Holmes-SQL: Benchmarking LLM Agents on Evidence-Aware Investigative Reasoning over Structured Databases · 图 2](../../assets/papers/P49_fig2.png)](https://aclanthology.org/2026.emnlp-main.1267.pdf#page=5)

> **读图**　图 2 从案件脚本同时生成数据库记录和评分依据。证据清单可用来检查调查过程，即使最终答案错误，也能看出遗漏了哪些线索。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1267/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/anpc849/Holmes-SQL) · 主主题 · [工具调用与数据探索](#exploration)

---

<a id="item-p54"></a>

**[ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration](../papers.md#p54)**

**arXiv 2025** · Paper

面对包含大量相似表和嵌套字段的数据库，ReFoRCE 先合并相似表的结构说明，必要时再筛选相关表。模型并行生成多条 SQL，依据执行反馈修正后对结果投票。若最高票并列，智能体才额外查询字段的类型和取值，再生成候选并投票决定答案。

[![ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration · 图 1](../../assets/papers/P54_fig1.png)](https://arxiv.org/pdf/2502.00675#page=2)

> **读图**　图 1 的港口例子中，首轮投票未能选出答案。系统随后检查列值，修正候选并重新投票，额外探查由平票触发。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2502.00675) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Snowflake-Labs/ReFoRCE) · 主主题 · [工具调用与数据探索](#exploration)

---

<a id="item-p76"></a>

**[APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL](../papers.md#p76)**

**KDD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p76) · Paper

表名和字段说明难以确定实际存储格式时，APEX-SQL 先把问题写成逻辑计划，筛出候选字段并并行试查，核实列的作用和跨表连接关系。生成查询时，系统按计划涉及的操作检索检查事项，例如排序前检查空值。智能体根据试查结果调整计划、生成候选并确认 SQL。

[![APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL · 图 2](../../assets/papers/P76_fig2.png)](https://arxiv.org/pdf/2602.16720#page=4)

> **读图**　图 2 上半部用逻辑计划指导表列探查，下半部根据具体操作检索编写提示，再用试查证据核对最终 SQL。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818075) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Tencent/APEX-SQL-Project) · 主主题 · [工具调用与数据探索](#exploration)

---

<a id="item-p77"></a>

**[PExA: Parallel Exploration Agent for Complex Text-to-SQL](../papers.md#p77)**

**ACL 2026** · Paper

为减少复杂查询逐步探查数据库的等待时间，PExA 把用户问题拆成可独立验证的测试项，并行生成和执行短 SQL。规划器根据返回内容决定是否还需补测，生成器再依据已验证的测试结果合成完整查询。系统执行最终 SQL，并将其反译成自然语言核对原问题。

[![PExA: Parallel Exploration Agent for Complex Text-to-SQL · 图 1](../../assets/papers/P77_fig1.png)](https://aclanthology.org/2026.acl-short.48.pdf#page=3)

> **读图**　图 1 中，短查询的结果先回到规划器，由它决定是否补测。完整 SQL 还需经过执行和语义核对。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-short.48/) · 主主题 · [工具调用与数据探索](#exploration) · [任务规划与智能体编排](#orchestration)

---

<a id="item-p125"></a>

**[CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks?](../papers.md#p125)**

**ICML 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p125) · Paper

CoDA-Bench 根据 Kaggle 数据集在分析笔记中共同出现的频率，把主题相近的文件放进同一目录环境。研究者从可复现的计算结果反推问题，记录所需文件和参考答案，经模型试答和人工复核后保留 1,009 道题。智能体只收到分析目标，需要在 Linux 沙箱中探索目录并编程作答，评测分别核对所用文件集合和最终答案。

[![CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks? · 图 1](../../assets/papers/P125_fig1.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26ar/zhang26ar.pdf#page=1)

> **读图**　图 1　上方对比代码任务与数据分析任务。下方示例要求先在混杂文件中找到相关表，再将 GDP 数值与国家名整合后计算答案。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/zhang26ar.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/CoDA-Bench) · 主主题 · [工具调用与数据探索](#exploration) · [多源与混合数据分析](#multi-source)

---

<a id="item-i05"></a>

**[Add and configure data sources in Fabric data agent](../reports.md#i05)**

报告 · Microsoft

Microsoft Fabric Data Agent 最多可组合五个数据源。指南按六类来源说明如何选源、限定查询范围和配置示例。SQL 服务按向量相似度检索问句与 SQL 示例，辅助生成 T-SQL。Power BI 语义模型的预览配置则允许在问题匹配时直接运行预写的 DAX。使用本体时，智能体依据实体绑定定位底层来源，由该来源按提问者权限执行查询。

[![](../../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) · 主主题 · [工具调用与数据探索](#exploration) · [多源与混合数据分析](#multi-source)

---

<a id="item-o10"></a>

**[LangChain · SQLDatabaseToolkit](../projects.md#o10)**

项目

LangChain 的 SQLDatabaseToolkit 为智能体提供列出可用表、读取表结构与样例行、检查 SQL 和执行查询四种工具。检查工具把 SQL 和数据库方言交给模型，要求它排查空值处理、连接列等常见错误。执行工具独立接收 SQL，返回结果或数据库报错。遇到未知列时，智能体可重查表结构，修改语句后重试。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/langchain-ai/langchain) · 主主题 · [工具调用与数据探索](#exploration)

---

<a id="item-o25"></a>

**[MCP Toolbox for Databases](../projects.md#o25)**

项目

MCP Toolbox 把数据库连接和工具定义集中在服务端，多个智能体可以复用同一套查询。以 PostgreSQL 为例，开发者可把酒店名称匹配规则写入 SQL，智能体只传酒店名，服务端按声明绑定参数并通过连接池执行。开发助手还可加载另一组工具，自行提交 SQL、检查查询计划或查看锁。

[![MCP Toolbox for Databases · 核心图](../../assets/projects/O25.png)](https://github.com/googleapis/mcp-toolbox/blob/5224f42ed68e70309192d64c98d890af16bf8454/docs/en/documentation/introduction/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/googleapis/mcp-toolbox) · 主主题 · [工具调用与数据探索](#exploration)

---

<a id="item-o26"></a>

**[APEX-SQL](../projects.md#o26)**

项目

APEX-SQL 在匹配表列和生成 SQL 时都让智能体查询数据库，检验对字段用途和取值格式的假设。模型先把问题拆成不依赖具体表名的计算步骤，再按表并行探查，汇总证据选出所需字段。生成阶段，程序按计划中的关键词匹配 SQL 编写提示，智能体根据查询结果和报错决定继续探查、修改候选或确认答案。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Tencent/APEX-SQL-Project) · 主主题 · [工具调用与数据探索](#exploration)

---

<a id="item-p09"></a>

**[StructGPT: A General Framework for Large Language Model to Reason over Structured Data](../papers.md#p09)**

**EMNLP 2023** · Paper

StructGPT 为知识图谱、数据表和关系数据库提供不同的读取接口。模型先根据问题选取关系、表或字段，再读取相应记录，将返回的数据转成文本，继续取证或生成答案。在数据库任务中，这个过程最终输出可执行的 SQL。

[![StructGPT: A General Framework for Large Language Model to Reason over Structured Data · 图 1](../../assets/papers/P09_fig1.png)](https://aclanthology.org/2023.emnlp-main.574.pdf#page=4)

> **读图**　图 1 底部的接口决定每次返回哪些数据。上方循环把返回值转成文本，让模型选择继续读取还是作答。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2023.emnlp-main.574/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCAIBox/StructGPT) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-p34"></a>

**[PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents](../papers.md#p34)**

**Findings of ACL 2026** · Paper

PV-SQL 处理两类常见错误，一类是误解数据库中的取值，另一类是生成 SQL 时遗漏问题中的要求。智能体先试查少量记录，确认名称缩写、字段含义等信息，再结合规则提取的约束生成 SQL。验证器检查语法、执行结果和对应的 SQL 结构，把报错或遗漏的约束交给模型逐轮修订。

[![PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents · 图 2](../../assets/papers/P34_fig2.png)](https://aclanthology.org/2026.findings-acl.1286.pdf#page=5)

> **读图**　图 2 的试查已确认加州缩写和延迟发货的定义，验证器仍发现年份条件缺失。查准字段值与覆盖全部要求是两项独立检查。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-acl.1286/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/magic-YuanTian/PV-SQL) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-p46"></a>

**[ReAcTable: Enhancing ReAct for Table Question Answering](../papers.md#p46)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p46) · Paper

表格中的一列可能同时包含姓名和国家缩写，回答按国家统计的问题需要先拆出信息。ReAcTable 让模型每轮选择执行 SQL、运行 Python 或直接回答。执行器把变换后的中间表交回模型，供下一轮继续筛选和聚合，系统还可对多次尝试的答案进行投票。

[![ReAcTable: Enhancing ReAct for Table Question Answering · 图 1](../../assets/papers/P46_fig1.png)](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf#page=2)

> **读图**　图 1 先用 SQL 选出前十名车手，接着用 Python 拆出国家缩写，最后交回 SQL 按国家计数。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/yunjiazhang/ReAcTable) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-p63"></a>

**[What Does Tool Ablation Measure? A Text-to-SQL Agent Study](../papers.md#p63)**

**arXiv 2026** · Paper

工具消融可能同时移除工具的执行能力和它提供的信息渠道，因而无法区分二者的贡献。作者以语义层 SQL 翻译器为例，引入只返回物理字段映射、不执行翻译的只读替代工具，并与保留或移除翻译器的条件对比。实验表明，执行功能与信息获取的贡献可能方向相反，直接消融可能掩盖这一差异。

[![What Does Tool Ablation Measure? A Text-to-SQL Agent Study · 图 2](../../assets/papers/P63_fig2.png)](https://arxiv.org/pdf/2611.41327#page=7)

> **读图**　图 2 加入只返回映射的对照组。将它分别与完整工具和移除工具的情形比较，可以分辨字段信息与翻译功能各自的作用。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.41327) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-p67"></a>

**[BIRD-RL: Scaling Agentic Reinforcement Learning over Stateful Data-Centric Environments](../papers.md#p67)**

**arXiv 2026** · Paper

BIRD-RL 研究如何在数据库状态会随操作改变的环境中训练智能体。系统采用轨迹级持久执行基础设施，在隔离不同训练轨迹数据库状态的同时安全复用数据库副本，并通过四阶段强化学习课程交替训练基础推理和基于交互反馈的探索能力。作者在 BIRD-CRITIC 等任务上评测 SQL 调试和生成能力。

[![BIRD-RL: Scaling Agentic Reinforcement Learning over Stateful Data-Centric Environments · 图 1](../../assets/papers/P67_fig1.png)](https://arxiv.org/pdf/2610.29426#page=2)

> **读图**　图 1 左侧逐步引入交互训练，右侧说明数据库副本如何分配和恢复。同一轨迹可以观察自己的改动，后续轨迹从恢复后的状态开始。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2610.29426) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/bird-bench/BIRD-RL) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-p71"></a>

**[SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications](../papers.md#p71)**

**NeurIPS 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p71) · Paper

用户报告 SQL 问题时，模型需要根据故障描述和原查询判断哪里出错，并保留用户原意。BIRD-CRITIC 在新数据库环境中重现真实问题，要求修订后的 SQL 通过该任务的全部测试。作者还构建 SIX-GYM，从正确查询反推故障，借助修复计划生成交互轨迹并微调出 BIRD-FIXER。

[![SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications · 图 2](../../assets/papers/P71_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bfbf4ec87e1e331f0b1adc483b53b6b-Paper-Conference.pdf#page=3)

> **读图**　图 2 将用户报告里的故障移入新的数据库环境。问题、错误查询、参考修复和测试随环境一起重写，以便复现并验证同一类错误。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-p75"></a>

**[A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark](../papers.md#p75)**

**arXiv 2026** · Paper

企业系统把工单等对象存成嵌套字段，并通过多种关系连接，生成 SQL 时容易漏表或重复计数。作者构建 DevRev NL2SQL 基准，并设计每次只生成一条候选 SQL 的智能体。它按需读取子字段信息，执行前检查连接和聚合粒度，失败后根据错误类型与尝试记录补查表结构或修正查询。

[![A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark · 图 1](../../assets/papers/P75_fig1.png)](https://arxiv.org/pdf/2609.04641#page=5)

> **读图**　图 1 先区分离线目录整理和在线生成。沿在线流程的反馈箭头，可以看出哪些错误需要重新读取更多字段信息。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2609.04641) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-p87"></a>

**[DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning](../papers.md#p87)**

**SIGMOD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p87) · Paper

用户说的业务术语可能与数据库中的字段名或编码不同。DIVER 把问题拆成子句，逐轮调用工具查询表结构和实际取值，把推测与查到的事实分开记录。它将核实后的字段、取值和计算规则整理成长短两种提示，供下游模型生成 SQL。作者在 BIRD 等数据集上比较了不同提示和模型的执行准确率。

[![DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning · 图 5](../../assets/papers/P87_fig5.png)](https://arxiv.org/pdf/2602.12064#page=4)

> **读图**　图 5　问题先拆成子句，查找助手依据工具反馈决定下一次探查。证据助手汇总已核实的事实，生成适配下游模型的提示。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3786640) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-p98"></a>

**[Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding](../papers.md#p98)**

**ICLR 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p98) · Paper

Chain-of-Table 用一张随推理过程变化的表来保存中间结果。模型先根据问题、当前表格和操作历史选择函数，再生成参数并执行筛选、分组或排序。下一轮直接读取处理后的表，直到能回答问题或核实陈述。论文在 WikiTQ 和 TabFact 上分别评测这两项能力。

[![Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding · 图 2](../../assets/papers/P98_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2024/file/f53fd88a4340063ecd258c0ae9948b40-Paper-Conference.pdf#page=5)

> **读图**　图 2　左侧根据表格和操作历史选择下一步函数，右侧为选定的函数填入参数。执行结果成为下一轮的输入。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f53fd88a4340063ecd258c0ae9948b40-Abstract-Conference.html) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-i07"></a>

**[AIP Analyst • Capabilities](../reports.md#i07)**

报告 · Palantir

Palantir AIP Analyst 可按名称、别名或描述查找本体中的对象类型，沿关系查找关联对象，形成对象集后执行分组聚合或 SQL 查询。需要分析底层数据时，可按对象类型找到支撑数据集，将查询结果接入后续 SQL。用户能逐项开关工具，智能体也能按类别调整工具，并在问题含糊时追问。

[![AIP Analyst • Capabilities · 核心图](../../assets/reports/I07.png)](https://www.palantir.com/docs/resources/foundry/aip-analyst/aip-analyst-tools.png)

[![](../../assets/icons/file.svg) 报告原文](https://www.palantir.com/docs/foundry/aip-analyst/capabilities) · 关联 · [工具调用与数据探索](#exploration) · [业务数据分析与可视化](#analytics) · [多轮交互与需求澄清](#interaction) · [记忆、技能与持续学习](#memory)

---

<a id="item-o04"></a>

**[Dataherald](../projects.md#o04)**

项目

Dataherald 提供面向关系数据库的自然语言转 SQL 接口。引擎按数据库连接检索相似问题及其示例 SQL，并取回管理员指令。选表工具按问题与表描述的向量相似度筛选候选表，再调整示例 SQL 引用表的相关性分数。智能体可查看表结构、核对字段取值，并根据试执行报错修改查询。

[![Dataherald · 核心图](../../assets/projects/O04.png)](https://raw.githubusercontent.com/Dataherald/dataherald/f8946182e6db55522b88cd5a831c788339b8fc42/services/engine/docs/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Dataherald/dataherald) · 关联 · [工具调用与数据探索](#exploration)

---

<a id="item-o05"></a>

**[Vanna（原仓库已归档）](../projects.md#o05)**

项目

Vanna 2.0 让应用沿用已有登录身份提供自然语言查数。工具注册表按用户组筛选模型可见的工具，执行前再核验权限。模型生成 SQL 后，查询工具把非空 SELECT 结果制成表格，另存 CSV 供绘图工具读取，只将预览和文件名交给模型。工具授权与行级过滤需分开处理，随附的 SQLite 执行器直接执行传入的 SQL。

[![Vanna（原仓库已归档） · 核心图](../../assets/projects/O05.png)](https://raw.githubusercontent.com/vanna-ai/vanna/365d0617c1a4567ffee1b19b40c27feb4206bfcf/img/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/vanna-ai/vanna) · 关联 · [工具调用与数据探索](#exploration) · [业务数据分析与可视化](#analytics)

---

<a id="item-o16"></a>

**[MARS-SQL](../projects.md#o16)**

项目

MARS-SQL 用多轮数据库交互训练自然语言转 SQL 模型。模型可先发出试探查询，依据执行结果调整下一步，再提交最终 SQL。训练时，程序比较候选与参考查询在同一数据库上返回的行集合，为同题多条轨迹计算奖励。推理时可按执行结果投票，或让生成式奖励模型结合推理记录与执行反馈，按回答“是”的概率挑选候选。

[![MARS-SQL · 核心图](../../assets/projects/O16.png)](https://raw.githubusercontent.com/YangHaolin0526/MARS-SQL/0ece2afaba42b66ec99c8cbc3252ea091f1ba4c0/figs/sql_agent0925.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/YangHaolin0526/MARS-SQL) · 关联 · [工具调用与数据探索](#exploration) · [任务规划与智能体编排](#orchestration)

**同页相关资料**

- [MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL](#item-p31) · ICML 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p31)
- [When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL](#item-p33) · EMNLP 2026
- [Learning to Retrieve: Dual-Level Long-Term Memory for Text-to-SQL Agents](#item-p41) · EMNLP 2026
- [AgentSM: Semantic Memory for Agentic Text-to-SQL](#item-p42) · arXiv 2026
- [InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation](#item-p109) · ICLR 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p109)
- [DeepAnalyze: Agentic Large Language Models for Autonomous Data Science](#item-p122) · ICML 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p122)
- [Scaling Generalist Data-Analytic Agents](#item-p123) · ICLR 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p123)
- [DB-GPT](#item-o01)
- [BIRD-INTERACT](#item-o14)
- [Data Formulator](#item-o34)
- [Data Agent Benchmark (DAB)](#item-b08)
- [Argo-Bench](#item-b18)
- [DA-Code](#item-b24)

[↑ 返回主题导航](#top)

<a id="interaction"></a>

## 多轮交互与需求澄清 · Multi-turn Interaction & Clarification

何时需要追问，如何将用户补充或修正的条件带入后续查询？

<a id="item-p03"></a>

**[CoSQL: A Conversational Text-to-SQL Challenge Towards Cross-Domain Natural Language Interfaces to Databases](../papers.md#p03)**

**EMNLP-IJCNLP 2019** · Paper

多轮查数时，用户可能省略上文提过的条件，也可能中途改变查询范围。CoSQL 收集了用户与 SQL 专家的对话，记录专家如何追问含糊的需求、执行查询并解释结果。作者在训练时未见过的数据库上分别评测模型能否识别用户意图、结合对话历史生成 SQL，以及用自然语言说明查询和结果。

[![CoSQL: A Conversational Text-to-SQL Challenge Towards Cross-Domain Natural Language Interfaces to Databases · 图 1](../../assets/papers/P03_fig1.png)](https://aclanthology.org/D19-1204.pdf#page=1)

> **读图**　图 1 中，用户确认仍只考虑有电视休息室的宿舍后，专家用 EXCEPT 排除其中有自习室的宿舍。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/D19-1204/) · 主主题 · [多轮交互与需求澄清](#interaction)

---

<a id="item-p14"></a>

**[BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions](../papers.md#p14)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p14) · Paper

BIRD-INTERACT 评测系统能否通过对话澄清含糊的数据库请求，并在执行失败后修正操作。环境由数据库、知识库和用户模拟器组成，涵盖查询以及会改变数据库状态的增删改任务。作者分别测试按指定协议交互和在预算内自主选择动作两种设置。

[![BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions · 图 3](../../assets/papers/P14_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/496b549556509bbb9770bf9d335c5800-Paper-Conference.pdf#page=6)

> **读图**　图 3 中两种模式共享数据库和用户模拟器。区别在于由协议规定交互阶段，还是由智能体在预算内选择动作。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) · 主主题 · [多轮交互与需求澄清](#interaction)

---

<a id="item-p30"></a>

**[MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training](../papers.md#p30)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p30) · Paper

多轮查询中，一条能执行的 SQL 也可能漏掉用户在前几轮指定的条件。MTSQL-R1 先用模型自己生成并答对的轨迹做监督微调，再用过程和结果奖励训练模型。模型执行候选查询，检查返回结果，再对照历史实体与条件核验，发现冲突就修改并重新执行，最后提交本轮 SQL。

[![MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training · 图 2](../../assets/papers/P30_fig2.png)](https://aclanthology.org/2026.acl-long.1563.pdf#page=3)

> **读图**　图 2 中间的对话展示了两种反馈。数据库报错帮助纠正字段名，对话记忆则用于检查修改后是否仍满足前文要求。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1563/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/taichengguo/MTSQL-R1) · 主主题 · [多轮交互与需求澄清](#interaction) · [记忆、技能与持续学习](#memory)

---

<a id="item-p82"></a>

**[ABISS: Evaluating Text-to-SQL Systems Through Agent Interaction](../papers.md#p82)**

**arXiv 2026** · Paper

ABISS 面向有歧义或无法回答的自然语言数据库请求，提出八类问题分类，并通过多智能体生成和分阶段校验构建评测样例。智能体与掌握隐藏意图的模拟用户多轮交互，可选择追问、提交 SQL 或说明无法作答的原因。作者发现，模型的重要失误是未能识别歧义便直接作答；获得缺失信息后，SQL 准确率更接近预先提供信息的设置。

[![ABISS: Evaluating Text-to-SQL Systems Through Agent Interaction · 图 2](../../assets/papers/P82_fig2.png)](https://arxiv.org/pdf/2607.23340#page=5)

> **读图**　图 2 左侧构造并验证问题，右侧展示评测时的交互。隐藏意图由模拟用户掌握，系统要通过提问获得所需信息。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2607.23340) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction) · 主主题 · [多轮交互与需求澄清](#interaction)

---

<a id="item-p91"></a>

**[Are Large Language Models Ready for Multi-Turn Tabular Data Analysis?](../papers.md#p91)**

**ICML 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p91) · Paper

CoTA 用多智能体模拟业务人员和分析人员围绕表格展开的连续对话，再标注每轮应完成的操作与答案。评测区分常规分析、执行操作、使用私有库及两者结合的场景，分别检查代码题和选择题。作者比较了直接作答、调用工具和利用对话反思的分析方式，考察模型如何将先前信息用于后续问题。

[![Are Large Language Models Ready for Multi-Turn Tabular Data Analysis? · 图 2](../../assets/papers/P91_fig2.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/li25aj/li25aj.pdf#page=4)

> **读图**　图 2　从表格资源出发，模拟环境为不同角色设置目标和场景，记录多轮交互，再从日志中整理出可评分的问题与答案。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/li25aj.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/tapilot-crossing/tapilot_code) · 主主题 · [多轮交互与需求澄清](#interaction) · [业务数据分析与可视化](#analytics)

---

<a id="item-o14"></a>

**[BIRD-INTERACT](../projects.md#o14)**

项目

BIRD-INTERACT 提供交互式 Text-to-SQL 评测环境。对话模式按固定顺序澄清需求、提交 SQL 和处理追问，智能体模式允许模型在预算内自行选择查文档、试跑 SQL 或询问模拟用户。ADK 版在首轮通过测试后重新执行提交的 SQL 并保存数据库快照，让后续任务能接着使用首轮创建的表或修改的数据。

[![BIRD-INTERACT · 核心图](../../assets/projects/O14.png)](https://raw.githubusercontent.com/bird-bench/BIRD-Interact/a0c1eedf9ed47e735687308311ea3d6cd2f32514/materials/workflow.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/bird-bench/BIRD-Interact) · 主主题 · [多轮交互与需求澄清](#interaction) · [工具调用与数据探索](#exploration)

---

<a id="item-b07"></a>

**[BIRD-INTERACT](../benchmarks.md#b07)**

评测 · [提出论文 · ICLR 2026](../papers.md#p14) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p14)

BIRD-INTERACT 为智能体提供数据库文档、知识库和模拟用户。对话模式按规定阶段澄清需求和处理追问，智能体模式允许自主选择提问、查看文档或执行 SQL。评测通过测试用例检查查询结果和数据库操作。

[![](../../assets/icons/file.svg) 评测来源](https://bird-interact.github.io/) · 主主题 · [多轮交互与需求澄清](#interaction)

---

<a id="item-b16"></a>

**[ABISS](../benchmarks.md#b16)**

评测 · [提出论文 · arXiv 2026](../papers.md#p82)

ABISS 用基于 BIRD 和 Spider 构造的自然语言问题，测试文本转 SQL 系统能否区分可回答、有歧义和无法回答的问题。系统最多可向模拟用户追问三次。可回答题和歧义题按最终 SQL 的执行结果与用户意图对应的参考结果是否等价计分，允许多返回列。无法回答时须解释原因，由掌握隐藏信息的评审模型多数表决。

[![ABISS · 核心图](../../assets/papers/P82_fig2.png)](https://arxiv.org/pdf/2607.23340#page=5)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction) · 主主题 · [多轮交互与需求澄清](#interaction)

---

<a id="item-p36"></a>

**[Reliable Text-to-SQL with Adaptive Abstention](../papers.md#p36)**

**PACMMOD (SIGMOD) 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p36) · Paper

当同一个词可能指向不同表或列时，RTS 在选择表和列的过程中识别容易出错的位置。它用共形预测校准语言模型各隐藏层的分类器，汇总预测后定位有疑问的表或列。系统可以暂停作答，也可以请用户确认候选项，再将选中的表和列交给 SQL 生成模型。

[![Reliable Text-to-SQL with Adaptive Abstention · 图 2](../../assets/papers/P36_fig2.png)](https://arxiv.org/pdf/2501.10858#page=2)

> **读图**　图 2 中的 race 有多种解释。三个分支分别展示暂停作答、请用户核实表名，以及让用户从候选项中给出线索。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709719) · 关联 · [多轮交互与需求澄清](#interaction)

---

<a id="item-p60"></a>

**[FINCH 2.0: Knowing When Not to Answer in Conversational Financial Text-to-SQL](../papers.md#p60)**

**arXiv 2026** · Paper

FINCH 2.0 用合成金融数据库和多轮对话评测模型何时应生成 SQL、追问或拒答。规划器先固定各轮的正确动作、现象标签和上下文依赖，再由语言模型编写对话，经自动校验和专家抽检。基准分别衡量动作选择、查询结果和扰动前后的一致表现，揭示模型在哪些歧义或跨轮指代下容易直接作答。

[![FINCH 2.0: Knowing When Not to Answer in Conversational Financial Text-to-SQL · 图 1](../../assets/papers/P60_fig1.png)](https://arxiv.org/pdf/2612.14463#page=2)

> **读图**　图 1 按轮次列出对话动作和参考查询。对照用户省略或改写的内容，可以看出哪些条件应从上一轮继承。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.14463) · 关联 · [多轮交互与需求澄清](#interaction)

---

<a id="item-i04"></a>

**[Conversational Analytics in Looker overview](../reports.md#i04)**

报告 · Google Cloud

Looker 对话分析让 Gemini 根据 LookML 字段定义和智能体指令，把业务用语映射到维度与度量。遇到“NY”这类可能指城市或州的取值，智能体可抽样检查字段或向用户追问。智能体选定字段、筛选条件、排序和返回条数后，Looker 按模型中的关联、聚合和权限规则生成并执行查询，再由 Gemini 解读结果。

[![](../../assets/icons/file.svg) 报告原文](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview) · 关联 · [多轮交互与需求澄清](#interaction)

---

<a id="item-b03"></a>

**[CoSQL](../benchmarks.md#b03)**

评测 · [提出论文 · EMNLP-IJCNLP 2019](../papers.md#p03)

CoSQL 用训练时未见的数据库测试多轮查询。模型根据库表结构和对话历史，逐轮为可查询的问题生成 SQL。遇到歧义时，输入可包含用户已确认的澄清内容。榜单按单问和整段对话分别统计忽略常量值的 SQL 结构匹配率和带值执行匹配率。另两项任务按 BLEU、逻辑正确率和语法评分评价查询结果解说，按准确率评价用户对话行为分类。

[![CoSQL · 核心图](../../assets/papers/P03_fig1.png)](https://aclanthology.org/D19-1204.pdf#page=1)

[![](../../assets/icons/file.svg) 评测来源](https://yale-lily.github.io/cosql) · 关联 · [多轮交互与需求澄清](#interaction)

---

<a id="item-b14"></a>

**[FINCH 2.0](../benchmarks.md#b14)**

评测 · [提出论文 · arXiv 2026](../papers.md#p60)

评测在合成金融数据库上逐轮回放英文对话。模型根据完整库表结构、当前问题和同一话题下的用户前文，提交 SQLite 查询、提出澄清问题或解释拒答原因。追问不会改变后续对话。原题及其所有对抗变体均须选对动作，可回答时查询结果与参考结果按单元格计算的 F₂ 还须达到 0.80，才算该轮通过。整段对话须每轮都通过。

[![FINCH 2.0 · 核心图](../../assets/papers/P60_fig1.png)](https://arxiv.org/pdf/2612.14463#page=2)

[![](../../assets/icons/file.svg) 评测来源](https://arxiv.org/abs/2612.14463) · 关联 · [多轮交互与需求澄清](#interaction)

**同页相关资料**

- [When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL](#item-p33) · EMNLP 2026
- [SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence](#item-p107) · PVLDB 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p107)
- [Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models](#item-p108) · PVLDB 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p108)
- [AIP Analyst • Capabilities](#item-i07) · Palantir
- [QueryGPT – Natural Language to SQL Using Generative AI](#item-i24) · Uber
- [DataFoundry / DataGallery DataAgent](#item-o18)
- [Data Formulator](#item-o34)

[↑ 返回主题导航](#top)

<a id="memory"></a>

## 记忆、技能与持续学习 · Memory, Skills & Continual Learning

如何保存和复用已验证的经验、工具操作与用户纠正的信息？

<a id="item-p41"></a>

**[Learning to Retrieve: Dual-Level Long-Term Memory for Text-to-SQL Agents](../papers.md#p41)**

**EMNLP 2026** · Paper

交互式查询开始时，智能体需要确定整体策略，执行中则要根据刚收到的数据库反馈选择下一步。MERIT 在任务开始时检索历史任务经验，每轮再用当前查询、上一步动作和观察结果检索操作片段。两层都先按相似度召回，再由各自的选择器挑出提示，分别用最终任务结果和过程奖励训练。

[![Learning to Retrieve: Dual-Level Long-Term Memory for Text-to-SQL Agents · 图 2](../../assets/papers/P41_fig2.png)](https://aclanthology.org/2026.emnlp-main.1986.pdf#page=4)

> **读图**　图 2 中，两层记忆更新的时机不同。任务层在起点读、终点写，操作层随每轮反馈更新，对应的奖励也分为最终结果与过程表现。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1986/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/YiboWANG214/MERIT) · 主主题 · [记忆、技能与持续学习](#memory) · [工具调用与数据探索](#exploration)

---

<a id="item-p42"></a>

**[AgentSM: Semantic Memory for Agentic Text-to-SQL](../papers.md#p42)**

**arXiv 2026** · Paper

AgentSM 针对同一数据库上的查询智能体反复查表、试查和验证的问题，将既有或离线合成的执行轨迹整理为可解释、可复用的结构化程序，而非仅保存原始对话或操作日志。智能体利用这些语义记忆指导后续的库表探索、查询执行及验证，减少重复交互，并在 Spider 2.0 上评估准确率、Token 用量和轨迹长度。

[![AgentSM: Semantic Memory for Agentic Text-to-SQL · 图 3](../../assets/papers/P42_fig3.png)](https://arxiv.org/pdf/2601.15709#page=4)

> **读图**　图 3 左侧把历史轨迹拆段保存，右侧先检索同库经验，再进行本轮表列匹配。复用的操作仍需在当前问题下执行和验证。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2601.15709) · 主主题 · [记忆、技能与持续学习](#memory) · [工具调用与数据探索](#exploration) · [任务规划与智能体编排](#orchestration)

---

<a id="item-p58"></a>

**[From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents](../papers.md#p58)**

**arXiv 2026** · Paper

FDABench2 将共享数据和业务知识的分析问题排成任务序列，考察智能体能否复用操作步骤、把学到的知识用于新问题，以及在数据或规则改变后区分新旧口径。作者根据匿名企业反馈组织公开数据，用参考程序和专家复核任务。评测让智能体带着不同的历史经验回答同一问题，比较正确率、工具调用量和成本。

[![From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents · 图 2](../../assets/papers/P58_fig2.png)](https://arxiv.org/pdf/2612.16865#page=4)

> **读图**　图 2 上半部说明关联任务如何构造和验证，下半部对照答案与操作轨迹。可分别检查正确率是否提升、工具调用是否减少。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.16865) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/fdabench/FDABench2) · 主主题 · [记忆、技能与持续学习](#memory) · [多源与混合数据分析](#multi-source)

---

<a id="item-p106"></a>

**[Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL](../papers.md#p106)**

**Findings of ACL 2026** · Paper

Memo-SQL 将问题分别按实体、嵌套层次和关系操作拆解，逐步执行子查询并检查结果。合成完整 SQL 后，系统用问题和查询骨架检索过去的错误、正确写法及修复建议，据此修改候选，再按不同解法的一致性选择结果。整个过程无需微调模型。

[![Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL · 图 2](../../assets/papers/P106_fig2.png)](https://aclanthology.org/2026.findings-acl.253.pdf#page=3)

> **读图**　图 2　左侧展示三种分解路径，中间通过执行反馈修订子查询，右侧先组合完整查询，再用历史修复案例逐条校正。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-acl.253/) · 主主题 · [记忆、技能与持续学习](#memory)

---

<a id="item-p124"></a>

**[EvoDS: Self-Evolving Autonomous Data Science Agent with Skill Learning and Context Management](../papers.md#p124)**

**KDD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p124) · Paper

数据科学任务反复涉及清洗、特征构造和建模，长时间运行还会积累大量日志。EvoDS 让专门的智能体在缺少工具时生成代码，执行并验证输出，先缓存有效技能，再将反复合成的同名技能加入常用工具。各智能体按任务目标汇报结果或失败原因，调度智能体通过强化学习决定何时压缩历史、如何安排下一步。

[![EvoDS: Self-Evolving Autonomous Data Science Agent with Skill Learning and Context Management · 图 1](../../assets/papers/P124_fig1.png)](https://arxiv.org/pdf/2606.03841#page=4)

> **读图**　图 1　左侧展示任务分派与执行循环，中间展示技能验证、缓存与两级上下文压缩。右侧展示如何用监督微调和强化学习联合训练调度与执行角色。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818002) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/usail-hkust/EvoDS) · 主主题 · [记忆、技能与持续学习](#memory) · [任务规划与智能体编排](#orchestration) · [自动化数据科学与建模](#data-science)

---

<a id="item-o29"></a>

**[MERIT](../projects.md#o29)**

项目

MERIT 为多轮自然语言转 SQL 智能体训练两套记忆选择器。任务开始时，智能体按用户问题检索完整交互轨迹，参考过去的解题策略。每轮行动前，它结合当前问题、上一轮动作和观察，查找相似情境下的工具调用及结果。两层都先按向量相似度召回候选，再用 PPO 训练的选择器筛选，训练信号分别来自任务最终奖励和过程奖励模型。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/YiboWANG214/MERIT) · 主主题 · [记忆、技能与持续学习](#memory)

---

<a id="item-b13"></a>

**[FDABench2](../benchmarks.md#b13)**

评测 · [提出论文 · arXiv 2026](../papers.md#p58)

智能体在同一数据空间内依次处理分析请求，可查阅只读数据库、文件和文档，并按实验设置沿用前题日志、笔记或程序。评测考查能否复用分析步骤、迁移业务知识，以及规则变更后能否区分新旧规则的适用范围。每题按指定字段提交 JSON，数值按容差核对，列表等按指定规则比对，全部确定性检查通过才算答对，过程评分项不计入准确率。Lite 中有 142 题由维护者判分。

[![FDABench2 · 核心图](../../assets/papers/P58_fig2.png)](https://arxiv.org/pdf/2612.16865#page=4)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/fdabench/FDABench2) · 主主题 · [记忆、技能与持续学习](#memory) · [业务数据分析与可视化](#analytics)

---

<a id="item-p81"></a>

**[TSSDA: An Autonomous Agent for Constructing a Time-Series Text-to-SQL Benchmark](../papers.md#p81)**

**arXiv 2026** · Paper

时序查询的时间窗口、采样间隔和算子组合相互约束，直接套用已有查询容易产生重复或无效样本。TSSDA 把语法和语义依赖组织成生成步骤，根据已有样本分布和执行反馈调整下一步选择，并在相似的时序条件下复用生成经验。作者据此构建 TERN，将问句与时序 SQL 配对，分基础、标准和分析三档评测。

[![TSSDA: An Autonomous Agent for Constructing a Time-Series Text-to-SQL Benchmark · 图 2](../../assets/papers/P81_fig2.png)](https://arxiv.org/pdf/2611.02132#page=4)

> **读图**　图 2 将工业数据结构和语法约束转换成可选步骤。执行反馈与历史经验共同影响下一步选用哪种时序操作。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.02132) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/chris265100/TSSDA) · 关联 · [记忆、技能与持续学习](#memory)

---

<a id="item-p131"></a>

**[Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning](../papers.md#p131)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p131) · Paper

表格问答中，选错一行就可能让后续计算出错。Table-Critic 先由判断智能体逐步检查推理过程，批评智能体按错误类型检索模板并定位首个错误。修订智能体从该步重新推导答案，检查通过后，整理智能体从修改记录中提炼模板供后续问题使用。

[![Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning · 图 1](../../assets/papers/P131_fig1.png)](https://aclanthology.org/2025.acl-long.853.pdf#page=2)

> **读图**　图 1　示例中，模型起初选错了球员所在的行。检查和批评智能体定位选行错误，修订智能体重新选择第 2 行并更新答案，下方展示模板树如何增添模板和分支。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.853/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Peiying-Yu/Table-Critic) · 关联 · [记忆、技能与持续学习](#memory)

---

<a id="item-i22"></a>

**[Introducing DataHub Analytics Agent](../reports.md#i22)**

报告 · DataHub

为减少 SQL 能执行却用错收入口径或查到过期数据的情况，DataHub Analytics Agent 在生成 SQL 前通过 MCP 和 Agent Context Kit 查询企业目录，按术语表解释指标，优先选取文档齐全、负责人活跃的表，并在数据过期时提示用户。对话中遇到未定义的术语或缺失的表说明时，智能体向目录提交草案，供数据团队审核。

[![](../../assets/icons/file.svg) 报告原文](https://datahub.com/blog/datahub-analytics-agent/) · 关联 · [记忆、技能与持续学习](#memory)

**同页相关资料**

- [MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training](#item-p30) · ACL 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p30)
- [QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report)](#item-p74) · arXiv 2026
- [DS-Agent: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](#item-p101) · ICML 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p101)
- [AIP Analyst • Capabilities](#item-i07) · Palantir
- [Inside OpenAI’s in-house data agent](#item-i11) · OpenAI
- [DataHub Analytics Agent](#item-o21)

[↑ 返回主题导航](#top)

<a id="analytics"></a>

## 业务数据分析与可视化 · Business Analytics & Visualization

如何计算业务指标、解释变化并生成图表或报告？

<a id="item-p11"></a>

**[InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks](../papers.md#p11)**

**ICML 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p11) · Paper

InfiAgent-DABench 评测智能体能否根据用户问题分析 CSV 文件并给出正确结果。作者构建了带参考答案和输出格式要求的分析题，让智能体规划步骤、编写并执行 Python，再核对最终答案。论文还比较了不同模型，并用同一框架评测专门训练的数据分析智能体。

[![InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks · 图 1](../../assets/papers/P11_fig1.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hu24s/hu24s.pdf#page=2)

> **读图**　图 1 的沙箱执行代码并把输出交还智能体。评分环节检查智能体据此提交的答案，代码成功运行只完成了中间一步。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v235/hu24s.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/InfiAgent/InfiAgent) · 主主题 · [业务数据分析与可视化](#analytics) · [自动化数据科学与建模](#data-science)

---

<a id="item-p51"></a>

**[DataLab: A Unified Platform for LLM-Powered Business Intelligence](../papers.md#p51)**

**ICDE 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p51) · Paper

DataLab 把数据准备、查询、分析和制图放在同一本可编辑的计算笔记本中。平台从历史脚本和数据血缘中提取业务知识，结合企业术语构建知识图谱，供各任务智能体查阅。智能体通过共享缓冲区交换中间结果，按单元格依赖选择上下文，用户可以修改生成的 SQL、Python 代码或图表后继续分析。

[![DataLab: A Unified Platform for LLM-Powered Business Intelligence · 图 1](../../assets/papers/P51_fig1.png)](https://arxiv.org/pdf/2412.02205#page=3)

> **读图**　图 1 上层展示不同智能体操作的笔记本，下层说明领域知识、通信和单元格依赖怎样决定它们能读取哪些上下文。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65448.2025.00326) · 主主题 · [业务数据分析与可视化](#analytics) · [任务规划与智能体编排](#orchestration)

---

<a id="item-p52"></a>

**[Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs](../papers.md#p52)**

**arXiv 2026** · Paper

企业限制直接访问数据库时，Analytic Agent 通过已有分析 API 回答指标查询和趋势分析问题。它从用户有权访问的组织目录中匹配团队或部门，选择接口，用日期函数处理时间范围，再构造和校验请求。系统将返回值整理成表格，按需生成图表，并按企业策略隐藏敏感信息。

[![Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs · 图 2](../../assets/papers/P52_fig2.png)](https://arxiv.org/pdf/2605.21027#page=2)

> **读图**　图 2 中，请求校验失败会退回接口选择步骤。通过校验的请求才会进入取数与绘图流程。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2605.21027) · 主主题 · [业务数据分析与可视化](#analytics) · [任务规划与智能体编排](#orchestration)

---

<a id="item-p80"></a>

**[Argo-Bench: Evaluating Data Agents on Enterprise-Scale Workflows](../papers.md#p80)**

**arXiv 2026** · Paper

Argo-Bench 模拟纽约外卖平台，把订单、结算等业务记录写入企业数据仓库，将模拟器中的欺诈标签和后续经营结果留给评分器使用。智能体只能通过给定时点前的仓库数据还原业务事实，借助 SQL 和 Python 提交预测、预算分配等决策。评分器根据隐藏状态和模拟后果打分，每项任务另有可执行的参考解。

[![Argo-Bench: Evaluating Data Agents on Enterprise-Scale Workflows · 图 1](../../assets/papers/P80_fig1.png)](https://arxiv.org/pdf/2610.02122#page=2)

> **读图**　图 1 下半部以预测为例。智能体只能访问截至四月底的数据，评分器可用五月的实际结果衡量预测质量。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2610.02122) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TextQLLabs/Argo-Bench) · 主主题 · [业务数据分析与可视化](#analytics) · [自动化数据科学与建模](#data-science)

---

<a id="item-p107"></a>

**[SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence](../papers.md#p107)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p107) · Paper

用户连续问数时，常省略上一轮的筛选条件或使用含义不明确的业务术语。SiriusBI 从对话中补齐条件，检索业务知识并按需追问，再根据领域和标注数据选择直接生成 SQL 或先构造语义表示。分析模块根据查询结果拆分任务，调用统计和预测工具生成报告。

[![SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence · 图 2](../../assets/papers/P107_fig2.png)](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf#page=3)

> **读图**　图 2　上方从对话补全走向意图澄清，中间的知识库为选表和查询提供业务定义。下方将 SQL 结果交给数据准备与分析工具。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TencentBigData-SiriusAI/SiriusBI) · 主主题 · [业务数据分析与可视化](#analytics) · [多轮交互与需求澄清](#interaction)

---

<a id="item-p108"></a>

**[Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models](../papers.md#p108)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p108) · Paper

面对陌生数据库，TiInsight 先从列到表再到整个库逐层归纳数据含义。系统用这些摘要识别歧义并拆解问题，筛出相关表列后生成 SQL，再根据执行计划与运行反馈修正查询。TiChart 根据结果列的类型和绘图规则选择图表。

[![Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models · 图 1](../../assets/papers/P108_fig1.png)](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf#page=3)

> **读图**　图 1　左侧按列、表、库汇总数据上下文。右侧自下而上展示问题拆解、TiSQL 查询与 TiChart 可视化。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf) · 主主题 · [业务数据分析与可视化](#analytics) · [多轮交互与需求澄清](#interaction)

---

<a id="item-p109"></a>

**[InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation](../papers.md#p109)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p109) · Paper

InsightBench 按 ServiceNow 表结构合成业务数据，预先设置诸如工单处理时间逐渐变长的现象。智能体拿到一个分析目标后，自行提出问题、编写代码、绘图并解释结果。评测将逐条发现和最终摘要分别与专家笔记比较。

[![InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation · 图 2](../../assets/papers/P109_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/0dfe31d6e703e138d46a7d2fced38b7c-Paper-Conference.pdf#page=4)

> **读图**　图 2　从工单表出发，研究者用斜率控制处理时长的变化，再记录每一步的问题、图表、解释以及是否发现了预设趋势。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ServiceNow/insight-bench) · 主主题 · [业务数据分析与可视化](#analytics) · [工具调用与数据探索](#exploration)

---

<a id="item-p121"></a>

**[nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow](../papers.md#p121)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p121) · Paper

用户想按产品统计投诉量并绘制柱状图时，产品名和投诉记录可能分属两张表。nvAgent 先筛选表列、解释连接关系，再用可视化查询语言（VQL）搭出图表和查询骨架，填入字段、连接条件与分组规则。验证智能体将 VQL 转为 Python 执行，出错时把信息交回规划智能体修改 VQL，成功后输出图表。

[![nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow · 图 2](../../assets/papers/P121_fig2.png)](https://aclanthology.org/2025.acl-long.960.pdf#page=3)

> **读图**　图 2　图中按产品统计投诉量。处理智能体根据产品编号关联产品表和投诉表，规划智能体生成柱状图查询，验证智能体执行代码并将错误反馈给规划智能体。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.960/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/geliang0114/nvAgent) · 主主题 · [业务数据分析与可视化](#analytics) · [任务规划与智能体编排](#orchestration)

---

<a id="item-p123"></a>

**[Scaling Generalist Data-Analytic Agents](../papers.md#p123)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p123) · Paper

DataMind 从电子表格和数据库中提取字段与样本行，把前一项任务的输出用作下一项的输入，生成多步分析问题。模型为每道题生成多条调用 Python 或 SQL 的分析轨迹，依据答案一致性和执行格式筛选训练样本。训练初期侧重模仿示范，随后逐渐提高强化学习的权重，让智能体根据代码运行结果探索其他解法。

[![Scaling Generalist Data-Analytic Agents · 图 2](../../assets/papers/P123_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/193cfa5ed44972ebcdac6d8516535b9c-Paper-Conference.pdf#page=3)

> **读图**　图 2　上半部分把表格转为多步问题，并筛选带有执行反馈的示范轨迹。下半部分展示智能体如何与解释器交互，同时接受专家示范和奖励信号的指导。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/193cfa5ed44972ebcdac6d8516535b9c-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/zjunlp/DataMind) · 主主题 · [业务数据分析与可视化](#analytics) · [工具调用与数据探索](#exploration)

---

<a id="item-i12"></a>

**[Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions](../reports.md#i12)**

报告 · Anthropic

Slack 用户往往只看到一两个数字，难以察觉指标口径已变。Anthropic 让 Claude Tag 每次会话重读数据仓库项目中的技能文件，按团队约定做漏斗分析或预测，并检索同期故障记录解释指标波动。团队限制共享服务账号可读的表和列，按业务域跟踪经语义层查询的比例，借此发现过时的技能或尚未覆盖的问题。

[![Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions · 核心图](../../assets/reports/I12.png)](https://assets.claude.com/6b2efdbb4fb54c3220f5c57ab7db76ec0e2fdf38.png)

[![](../../assets/icons/file.svg) 报告原文](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions) · 主主题 · [业务数据分析与可视化](#analytics)

---

<a id="item-i15"></a>

**[Inside Vera, DoorDash’s Data Agent](../reports.md#i15)**

报告 · DoorDash · 2026-09-16

DoorDash 的数据源分散，同一指标在不同业务线可能有不同口径。Vera 并行检索业务人员编写的指标说明和已建模的表、字段与关联关系，将查询限制在已验证的数据源内。团队从日常讨论和工单中提炼评测题，由业务负责人审核，用这些题决定新知识何时可以启用，并检查系统是否选对表、答对问题。

[![Inside Vera, DoorDash’s Data Agent · 核心图](../../assets/reports/I15.png)](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)

[![](../../assets/icons/file.svg) 报告原文](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/) · 主主题 · [业务数据分析与可视化](#analytics)

---

<a id="item-i21"></a>

**[Now everyone can put data to work](../reports.md#i21)**

报告 · OpenAI

ChatGPT Work 的 Data agent 让业务人员在对话中追查指标变化。它结合获准连接的数据源和企业文档，借助 dbt、已有 BI 看板等提供的指标定义和数据关系解释结果，查询沿用连接账户的表、行、列权限。用户可追问并查看证据，把分析转成团队能编辑、刷新和共享的交互式看板。

[![](../../assets/icons/file.svg) 报告原文](https://openai.com/index/put-data-to-work/) · 主主题 · [业务数据分析与可视化](#analytics) · [多源与混合数据分析](#multi-source)

---

<a id="item-o07"></a>

**[PandasAI](../projects.md#o07)**

项目

PandasAI 让用户用自然语言查询一个或多个数据框并生成图表。模型根据表信息和问题编写 Python 代码，按提示用 SQL 完成关联、分组和聚合。程序检查代码中是否调用指定的查询函数，对普通数据框用 DuckDB 执行查询。若执行或解析结果时报错，系统会把代码和异常信息交回模型修改，在重试次数内重新执行。

[![PandasAI · 核心图](../../assets/projects/O07.png)](https://raw.githubusercontent.com/Sinaptik-AI/pandas-ai/bbbb771d31062d81f6fa19bafb40620d5cbe48f4/assets/histogram-chart.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Sinaptik-AI/pandas-ai) · 主主题 · [业务数据分析与可视化](#analytics)

---

<a id="item-o20"></a>

**[nao](../projects.md#o20)**

项目

nao 让数据团队把数仓元数据、dbt 项目和业务规则整理成分析智能体可读的文件。用户在对话中提问，智能体可调用数仓查询，再用本地 DuckDB 联查已有结果与文件，并将分析做成可分享的交互式报表。团队修改上下文后，可用预设问题重跑测试，将实际结果与参考 SQL 的查询结果比对。

[![nao · 核心图](../../assets/projects/O20.png)](https://raw.githubusercontent.com/getnao/nao/212d8d477bb36e0785f961c9aea0debe3dadbb83/.github/images/nao_UI.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/getnao/nao) · 主主题 · [业务数据分析与可视化](#analytics)

---

<a id="item-o24"></a>

**[Lightdash](../projects.md#o24)**

项目

Lightdash 让仪表盘和分析智能体共用 dbt 或 Lightdash YAML 中定义的指标、维度和表连接。智能体选定字段和筛选条件后，查询工具先核对模型，后端再根据所选字段和强制筛选条件确定要连接的表，生成 SQL。核心 BI 可开源自托管，云版提供智能体，自托管实例在生产环境使用该智能体工具需企业订阅。

[![Lightdash · 核心图](../../assets/projects/O24.png)](https://raw.githubusercontent.com/lightdash/lightdash/9aa6abcb2972cc00f21cc0bd9209a80723a0b5a1/static/screenshots/lightdash_preview.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/lightdash/lightdash) · 主主题 · [业务数据分析与可视化](#analytics)

---

<a id="item-o34"></a>

**[Data Formulator](../projects.md#o34)**

项目

Data Formulator 把分析问题、派生表和可编辑图表串成可分支的 Data Thread。分析者可以回到同一步提出不同问题，并排比较结果。智能体提交 Python 数据转换代码和图表规格，运行时执行后把结果摘要或错误交回智能体，供它决定下一步。生成报告时可按标识引用本轮图表。

[![Data Formulator · 核心图](../../assets/projects/O34.png)](https://raw.githubusercontent.com/microsoft/data-formulator/5477f0e236426dc8f74a498ec400414fba7fbc0f/public/data-formulator-screenshot.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/microsoft/data-formulator) · 主主题 · [业务数据分析与可视化](#analytics) · [多轮交互与需求澄清](#interaction) · [工具调用与数据探索](#exploration)

---

<a id="item-b05"></a>

**[InfiAgent-DABench](../benchmarks.md#b05)**

评测 · [提出论文 · ICML 2024](../papers.md#p11) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p11)

智能体根据 CSV 文件、问题和计算约束，在 Python 沙箱中运行代码，可根据报错修改代码，最后提交统计量或模型预测准确率等答案。论文中的评测流程用 GPT-3.5 统一答案格式，再用正则表达式提取各项结果，与标准答案逐项精确匹配。全部子题答对才算整题正确，准确率按整题计算。该基准只评有确定答案的问题，不评图表质量。

[![InfiAgent-DABench · 核心图](../../assets/papers/P11_fig1.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hu24s/hu24s.pdf#page=2)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/InfiAgent/InfiAgent) · 主主题 · [业务数据分析与可视化](#analytics) · [自动化数据科学与建模](#data-science)

---

<a id="item-b18"></a>

**[Argo-Bench](../benchmarks.md#b18)**

评测 · [提出论文 · arXiv 2026](../papers.md#p80)

Argo-Bench v1.5 围绕模拟纽约外卖平台设置了 209 道运营题。智能体按题目限定的时间范围用只读 SQL 探查数据仓库，在 Python 中分析并提交封禁名单、预测值或看板数据源。远程服务按对应版本的隐藏答案给提交记录打分，文字回答不计分。无密钥时，本地只能统计正式任务的提交率。重建仓库后，分数与 v1.1 不可直接比较。

[![Argo-Bench · 核心图](../../assets/papers/P80_fig1.png)](https://arxiv.org/pdf/2610.02122#page=2)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/TextQLLabs/Argo-Bench) · 主主题 · [业务数据分析与可视化](#analytics) · [工具调用与数据探索](#exploration) · [自动化数据科学与建模](#data-science)

---

<a id="item-b25"></a>

**[DABstep](../benchmarks.md#b25)**

评测

DABstep 以 Adyen 的支付分析工作为原型，首版用合成数据考查欺诈率和手续费等问题。智能体可反复执行代码，结合交易表、费率规则和业务手册，按题目要求提交短文本、数值或列表。排行榜按题判对错，数值采用自适应容差，字符串归一化后按相似度阈值匹配，列表归一化后逐项比较。

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/blog/dabstep) · 主主题 · [业务数据分析与可视化](#analytics) · [多源与混合数据分析](#multi-source)

---

<a id="item-w09"></a>

**[Analytics Agent Articles](../resources.md#w09)**

学习资源

收集企业数据团队建设分析智能体的文章，提供按团队和问题浏览的入口。

[![](../../assets/icons/github.svg) 资源入口](https://github.com/GetCassis/analytics-agent-articles) · 主主题 · [业务数据分析与可视化](#analytics)

---

<a id="item-p74"></a>

**[QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report)](../papers.md#p74)**

**arXiv 2026** · Paper

QwenPaw-Data 将企业数据分析拆分为三个协作子系统：DataBridge 以元数据图、知识图和执行轨迹图提供业务语义与证据；Skill-Hub 将专家分析方法封装成可复用、可验证的技能；Host 在可控运行环境中组织执行并保存分析产物。系统将语义、方法、轨迹和反馈持续沉淀回知识资产，支撑后续分析任务，作者在阿里巴巴内部场景及公开评测中验证该架构。

[![QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report) · 图 1](../../assets/papers/P74_fig1.png)](https://arxiv.org/pdf/2607.11019#page=7)

> **读图**　图 1 中，DataBridge 提供证据，Skill-Hub 提供分析方法。Host 负责调度两者，并在流程中断后恢复执行。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2607.11019) · 关联 · [业务数据分析与可视化](#analytics) · [记忆、技能与持续学习](#memory) · [任务规划与智能体编排](#orchestration)

---

<a id="item-p110"></a>

**[DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle](../papers.md#p110)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p110) · Paper

DAComp 将企业数据工作拆成四类独立任务。智能体根据需求编写设计说明，按规格建立或修改相互依赖的 SQL 文件，或从业务数据出发撰写分析报告。实现与变更任务在 DuckDB 中运行并对照参考结果，设计与分析任务按分层评分细则评阅。

[![DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle · 图 1](../../assets/papers/P110_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/aad9770292214981177c694368fae6e2-Paper-Conference.pdf#page=2)

> **读图**　图 1　以识别长期停滞的销售机会为例，图中依次给出设计文档、SQL 依赖图、需求变更和分析报告四种交付物。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aad9770292214981177c694368fae6e2-Abstract-Conference.html) · 关联 · [业务数据分析与可视化](#analytics)

---

<a id="item-i11"></a>

**[Inside OpenAI’s in-house data agent](../reports.md#i11)**

报告 · OpenAI

相似数据表可能只在流量范围上有差别，单看字段和历史查询很难选对。OpenAI 的内部数据智能体用 Codex 追溯建表代码，每天将提取的口径、表使用记录和专家注释合并建索引。分析时按需检索，遇到意外空结果就检查连接和筛选条件，修正后重试。团队用人工编写的参考 SQL 及其执行结果持续检查回归。

[![Inside OpenAI’s in-house data agent · 核心图](../../assets/reports/I11.png)](https://images.ctfassets.net/kftzwdyauwt9/1ZQ17A7DpqoQwM5FY5mPQb/db3ec91b07b5c4760d212fb918df53f7/oai_in-house_data_agent_How_it_works_desktop-light.svg?w=1800&fm=png)

[![](../../assets/icons/file.svg) 报告原文](https://openai.com/index/inside-our-in-house-data-agent/) · [中文原文](https://openai.com/zh-Hans-CN/index/inside-our-in-house-data-agent/) · 关联 · [业务数据分析与可视化](#analytics) · [记忆、技能与持续学习](#memory)

---

<a id="item-i20"></a>

**[What’s new with Google Data Cloud](../reports.md#i20)**

报告 · Google Cloud

Google Cloud 按周汇总数据产品更新。围绕对话式分析，Knowledge Catalog 把不同平台的指标公式、关联路径和底表组织成上下文图，供智能体查询时复用。团队可将已发布的 BigQuery 智能体配置导出到 Git，用 Cloud Build 跨环境部署。汇总还介绍了用合成数据和参考答案测试智能体、按语义评估 SQL 的方法。

[![](../../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud) · 关联 · [业务数据分析与可视化](#analytics)

---

<a id="item-o01"></a>

**[DB-GPT](../projects.md#o01)**

项目

DB-GPT 让分析人员把指标口径和分析步骤分别保存为已发布的定义和可复用的工作流。生成 SQL 前，智能体可在当前数据源中查找业务术语，按版本读取指标公式与维度。查询工具检查 SQL 是否只读，执行后将结果预览交给模型，并保留 SQL 和结果表供用户复查。工作流可并行安排趋势分析与数据质量检查，再汇总复核数字。

[![DB-GPT · 核心图](../../assets/projects/O01.png)](https://raw.githubusercontent.com/eosphoros-ai/DB-GPT/6b2577eb06beeb22dfbb1b236acb8fa55885b83d/assets/readme-en/workflow.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/eosphoros-ai/DB-GPT) · 关联 · [业务数据分析与可视化](#analytics) · [工具调用与数据探索](#exploration) · [任务规划与智能体编排](#orchestration)

---

<a id="item-o02"></a>

**[WrenAI](../projects.md#o02)**

项目

WrenAI 为已有智能体提供可共享的业务语义和查询引擎。团队用 MDL 定义模型、指标和表间关系，智能体检索相关定义与已确认的查询示例，针对逻辑模型编写 SQL。WrenAI 的 Rust 引擎展开模型和计算字段，规划器把展开结果写入公用表表达式（CTE），转换成目标数据库的 SQL 方言，再由连接器提交执行。

[![WrenAI · 核心图](../../assets/projects/O02.png)](https://raw.githubusercontent.com/Canner/WrenAI/2d0a3b0eca3ee5c4a1e75a21ebf5cb6575496112/misc/wren-ai-architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Canner/WrenAI) · 关联 · [业务数据分析与可视化](#analytics)

---

<a id="item-o19"></a>

**[Datus Agent](../projects.md#o19)**

项目

Datus Agent 把表结构、参考 SQL、指标定义和业务规则组织成可检索的知识库，供不同业务域的子智能体生成 SQL、查询指标和制作报表。其中 AskMetrics 优先沿主题树匹配已有指标，核对计算公式与字段含义后选定分组和时间粒度，由 Dosi 编译并执行查询。若现有指标无法回答问题，默认会说明缺口，不自行编写 SQL 补算。

[![Datus Agent · 核心图](../../assets/projects/O19.png)](https://raw.githubusercontent.com/Datus-ai/Datus-agent/b3cfce5dff4d9f97872262e6c2b6b142c80680ad/docs/assets/datus_architecture.svg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Datus-ai/Datus-agent) · 关联 · [业务数据分析与可视化](#analytics)

---

<a id="item-o21"></a>

**[DataHub Analytics Agent](../projects.md#o21)**

项目

DataHub Analytics Agent 将自然语言问题转成 SQL，交给数据仓库执行，再根据结果生成图表。接入可选的 DataHub 目录后，智能体可检索指标定义，核对文档推荐的表与实际字段。若用户在对话中纠正了口径，智能体还可据此提议修订文档，经用户确认后写回目录，供后续查询检索。

[![DataHub Analytics Agent · 核心图](../../assets/projects/O21.png)](https://raw.githubusercontent.com/datahub-project/analytics-agent/90e34d49742852cd70b8ec506ba0ffaa1fe1bf90/docs/analytics-agent.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/datahub-project/analytics-agent) · 关联 · [业务数据分析与可视化](#analytics) · [记忆、技能与持续学习](#memory)

---

<a id="item-o23"></a>

**[SQLBot](../projects.md#o23)**

项目

SQLBot 将对话中的追问补全为本轮分析意图，用提取的业务词及同义词匹配数据表，再用完整意图检索相似问法及对应的 SQL 示例。模型结合表结构、术语和示例生成 SQL。后端从语句中解析实际引用的表，在启用清单检查时核对访问范围，再按请求返回 SQL、查询结果或图表。

[![SQLBot · 核心图](../../assets/projects/O23.png)](https://github.com/user-attachments/assets/8bc40db1-2602-4b68-9802-b9be36281967)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/dataease/SQLBot) · 关联 · [业务数据分析与可视化](#analytics)

**同页相关资料**

- [UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data](#item-p78) · ACL 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p78)
- [DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models](#item-p85) · EMNLP 2024
- [DSAgentBench: Can Agents Automate End-to-End Data-Science Workflows in Real Computer Environments?](#item-p86) · EMNLP 2026
- [Are Large Language Models Ready for Multi-Turn Tabular Data Analysis?](#item-p91) · ICML 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p91)
- [DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?](#item-p103) · ICLR 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p103)
- [DeepAnalyze: Agentic Large Language Models for Autonomous Data Science](#item-p122) · ICML 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p122)
- [AIP Analyst • Capabilities](#item-i07) · Palantir
- [Vanna（原仓库已归档）](#item-o05)
- [DataFoundry / DataGallery DataAgent](#item-o18)
- [DeepAnalyze](#item-o22)
- [Data Agent Kit](#item-o33)
- [FDABench2](#item-b13)
- [UniDataBench](#item-b21)
- [DA-Code](#item-b24)
- [DSAgentBench](#item-b26)

[↑ 返回主题导航](#top)

<a id="multi-source"></a>

## 多源与混合数据分析 · Multi-source & Hybrid Data Analytics

如何对齐多个数据库、文档和其他数据源中的实体与证据？

<a id="item-p15"></a>

**[Can AI Agents Answer Your Data Questions? A Benchmark for Data Agents](../papers.md#p15)**

**EMNLP 2026** · Paper

DAB 面向真实企业中数据分散、重复或不一致，以及关键信息藏在文本中的分析场景。作者依据六个行业的生产 Data Agent 调研构建评测，包含 104 个问题、17 个数据集和 4 种数据库管理系统，要求智能体跨源检索、转换和合并证据，并以最终答案衡量端到端能力。

[![Can AI Agents Answer Your Data Questions? A Benchmark for Data Agents · 图 1](../../assets/papers/P15_fig1.png)](https://aclanthology.org/2026.emnlp-main.1872.pdf#page=2)

> **读图**　图 1 将工具调用与跨库取数分开展示。对照两幅子图，可以追踪智能体怎样把前一个库的查询结果用于下一步操作。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1872/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ucbepic/DataAgentBench) · 主主题 · [多源与混合数据分析](#multi-source) · [任务规划与智能体编排](#orchestration)

---

<a id="item-p78"></a>

**[UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data](../papers.md#p78)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p78) · Paper

UniDataBench 从行业报告提取分析结论，合成保留相应趋势的跨来源数据，评测智能体能否重新发现这些趋势并写出分析摘要。配套的 ReActInsight 根据字段名称、类型和样例值寻找数据间的连接关系，把业务目标拆成子问题。它在沙箱中执行和修正 SQL 或 Python 代码，再依据图表和计算结果汇总发现。

[![UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data · 图 3](../../assets/papers/P78_fig3.png)](https://aclanthology.org/2026.acl-long.1556.pdf#page=6)

> **读图**　图 3 用销售下滑展示分析顺序。先定位跨来源关联，再分解问题、执行代码，最后把计算结果和图表写入结论。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1556/) · 主主题 · [多源与混合数据分析](#multi-source) · [业务数据分析与可视化](#analytics)

---

<a id="item-p79"></a>

**[DataSpace: Benchmarking Data Agents for Verifiable Analytics over Heterogeneous Workspaces](../papers.md#p79)**

**arXiv 2026** · Paper

DataSpace 要求智能体在同一工作区的数据库、文件、文档和视频中定位分析所需的信息，提交包含全部结果的 CSV 表。作者从可执行的 Text-to-SQL 任务出发，转换语言、抽样关联记录并将证据分布到不同载体，经专家复核后固定答案。评测器按任务指定的类型、精度和行序规则核对整张表。

[![DataSpace: Benchmarking Data Agents for Verifiable Analytics over Heterogeneous Workspaces · 图 2](../../assets/papers/P79_fig2.png)](https://arxiv.org/pdf/2608.03451#page=4)

> **读图**　图 2 从已有 SQL 任务生成多种载体中的证据。复核后同时得到智能体可见的工作区，以及评分器使用的答案表和判分配置。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2608.03451) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DataSpace) · 主主题 · [多源与混合数据分析](#multi-source)

---

<a id="item-o08"></a>

**[MindsDB · MindsHub 查询引擎](../projects.md#o08)**

项目

MindsHub 工作台通过 MindsDB 查询引擎访问多个数据源。引擎把一条 SQL 拆成执行步骤，将数据源能处理的计算下推给原生引擎。跨库连接只能部分下推时，执行器从各源取回结果，按表别名区分同名列，再在本地按连接条件合并数据。源端不支持的语法仍可能报错。

[![MindsDB · MindsHub 查询引擎 · 核心图](../../assets/projects/O08.png)](https://raw.githubusercontent.com/mindsdb/data-vault/37ccd07febc9c4a20bd5c1fcd4f677efac553dc9/docs/assets/mindsdb-fqe.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/mindsdb/mindshub) · 主主题 · [多源与混合数据分析](#multi-source)

---

<a id="item-o18"></a>

**[DataFoundry / DataGallery DataAgent](../projects.md#o18)**

项目

DataFoundry 是面向多源数据分析的工作台。智能体先查看表结构，再由 Data Gateway 检查并执行只读 SQL。后端保存运行事件、SQL 审计记录和结果表，用户可以从检查点分支，保留原分析路径。选中表格局部追问时，后端核对会话，从结果预览中提取所选行列，连同列名和预览行数交给模型。

[![DataFoundry / DataGallery DataAgent · 核心图](../../assets/projects/O18.png)](https://raw.githubusercontent.com/datagallery-ai/DataAgent/5cf7d364e2eddf69f84a1ac2eb0a606e069c67a4/docs/assets/readme/runtime-flow.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/datagallery-ai/DataAgent) · 主主题 · [多源与混合数据分析](#multi-source) · [业务数据分析与可视化](#analytics) · [多轮交互与需求澄清](#interaction)

---

<a id="item-o30"></a>

**[DataAgentBench](../projects.md#o30)**

项目

DataAgentBench 用 12 个数据集的 54 道题评测跨库问答，要求智能体处理格式不一致的关联键、非结构化文本和领域规则。内置智能体可用只读查询取数，再用容器中的 Python 处理跨库结果。每题有独立校验器，可按题意接受并列答案。榜单先计算每题多次运行的通过率，在各数据集内取平均，再对数据集等权平均。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/ucbepic/DataAgentBench) · 主主题 · [多源与混合数据分析](#multi-source)

---

<a id="item-o31"></a>

**[DataSpace](../projects.md#o31)**

项目

DataSpace 评测智能体能否从同一任务的表格、数据库、文档和视频中找出证据，合并为完整的 CSV 结果表。评测器忽略列名和列序，按每题规定的类型、单位和精度尝试一一匹配各列，再核对整行及重复次数。只有整表匹配才算答对。410 道题均公开输入，其中 60 道提供参考表和判分配置，可在本地计分。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/HKUSTDial/DataSpace) · 主主题 · [多源与混合数据分析](#multi-source)

---

<a id="item-b08"></a>

**[Data Agent Benchmark (DAB)](../benchmarks.md#b08)**

评测 · [提出论文 · EMNLP 2026](../papers.md#p15)

智能体根据自然语言问题和库表说明，可反复只读查询多个数据库并运行 Python，对齐格式不一致的关联键，从文本中提取信息，按业务规则计算并提交答案。逐题脚本检查数值是否在容差内、集合元素是否齐全。Pass@1 先在各数据集内平均每题通过率，再对各数据集等权平均。仅覆盖答案确定的只读分析。

[![Data Agent Benchmark (DAB) · 核心图](../../assets/papers/P15_fig1.png)](https://aclanthology.org/2026.emnlp-main.1872.pdf#page=2)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/ucbepic/DataAgentBench) · 主主题 · [多源与混合数据分析](#multi-source) · [工具调用与数据探索](#exploration)

---

<a id="item-b19"></a>

**[DataSpace](../benchmarks.md#b19)**

评测 · [提出论文 · arXiv 2026](../papers.md#p79)

智能体收到自然语言问题和独立工作目录，可用 SQL、代码及文档和视频解析工具整合多源证据，提交完整的 CSV 结果表。评测器忽略列名和列序，按类型和精度规范化数值，逐行核对内容及重复次数，仅在题目要求排序时检查行序。整表匹配才算答对，未提交的题目计为错误。官方统计全部 410 题的正确率，公开答案仅供本地核验其中 60 题。

[![DataSpace · 核心图](../../assets/papers/P79_fig2.png)](https://arxiv.org/pdf/2608.03451#page=4)

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/HKUSTDial/DataSpace) · 主主题 · [多源与混合数据分析](#multi-source)

---

<a id="item-b21"></a>

**[UniDataBench](../benchmarks.md#b21)**

评测 · [提出论文 · ACL 2026](../papers.md#p78) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p78)

智能体用代码读取基于行业报告合成的 CSV、SQLite、NoSQL 或文本资料，围绕业务问题提取分析结论。各方法提交相同数量的结论。评测器为每条参考结论选出 G-Eval 相似度最高的生成结论，取这些分数的均值，另将生成结论的摘要与参考摘要对照，评估连贯性和正确性。基准考查能否找回预设规律，不衡量开放式探索能力。

[![UniDataBench · 核心图](../../assets/papers/P78_fig3.png)](https://aclanthology.org/2026.acl-long.1556.pdf#page=6)

[![](../../assets/icons/file.svg) 评测来源](https://aclanthology.org/2026.acl-long.1556/) · 主主题 · [多源与混合数据分析](#multi-source) · [业务数据分析与可视化](#analytics)

---

<a id="item-p118"></a>

**[MultiHiertt: Numerical Reasoning over Multi Hierarchical Tabular and Textual Data](../papers.md#p118)**

**ACL 2022** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p118) · Paper

MultiHiertt 从企业年报构建问答样本，为每道题标注支撑证据与推理步骤。例如，要计算上一年获得资金最多的部门销售额增加了多少，模型须先在资金表中确定部门，再到销售表中找到两年的对应数据。基线 MT2Net 将单元格与各级行列表头写成句子，连同正文检索证据，再选择抽取原文片段或生成并执行算术程序。

[![MultiHiertt: Numerical Reasoning over Multi Hierarchical Tabular and Textual Data · 图 3](../../assets/papers/P118_fig3.png)](https://aclanthology.org/2022.acl-long.454.pdf#page=6)

> **读图**　图 3　左侧问题要求先按资金额确定部门，再计算销售额增量。检索模块从表格和正文筛选证据，右侧推理模块按答案类型选择片段抽取或程序计算。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2022.acl-long.454/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/psunlpgroup/MultiHiertt) · 关联 · [多源与混合数据分析](#multi-source)

---

<a id="item-o09"></a>

**[LlamaIndex · SQL 检索与联合查询](../projects.md#o09)**

项目

LlamaIndex 的表检索组件把各表的结构和说明建成索引，按问题选出相关表，再把表结构和可选的样例行、列值交给模型生成 SQL，避免把整个库的表结构塞进提示词。联合查询引擎还能用 SQL 查出的实体改写问题，例如先找出人口最多的城市，再查该市的文化活动，最后合并数据库和文档两边的回答。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/run-llama/llama_index) · 关联 · [多源与混合数据分析](#multi-source)

**同页相关资料**

- [From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents](#item-p58) · arXiv 2026
- [KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes](#item-p120) · ICLR 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p120)
- [CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks?](#item-p125) · ICML 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p125)
- [Add and configure data sources in Fabric data agent](#item-i05) · Microsoft
- [Now everyone can put data to work](#item-i21) · OpenAI
- [DeepAnalyze](#item-o22)
- [DABstep](#item-b25)

[↑ 返回主题导航](#top)

<a id="data-science"></a>

## 自动化数据科学与建模 · Automated Data Science & Modeling

智能体如何完成统计分析、特征构建、模型训练和实验比较？

<a id="item-p85"></a>

**[DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models](../papers.md#p85)**

**EMNLP 2024** · Paper

DA-Code 把真实项目中的数据整理、探索性分析和机器学习任务放入可执行的工作环境。基线智能体 DA-Agent 读取任务与本地文件，通过 Bash、Python 和 SQL 检查数据、运行代码并依据反馈修正，最后提交结果文件或文本。评测脚本按输出类型核对表格和图表，或对机器学习指标做归一化评分。

[![DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models · 图 2](../../assets/papers/P85_fig2.png)](https://aclanthology.org/2024.emnlp-main.748.pdf#page=3)

> **读图**　图 2 中，任务设计者同时准备数据、执行环境和评分脚本。另一位标注者再核对难度与评分规则，检查任务能否复现。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2024.emnlp-main.748/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/yiyihum/da-code) · 主主题 · [自动化数据科学与建模](#data-science) · [业务数据分析与可视化](#analytics)

---

<a id="item-p86"></a>

**[DSAgentBench: Can Agents Automate End-to-End Data-Science Workflows in Real Computer Environments?](../papers.md#p86)**

**EMNLP 2026** · Paper

DSAgentBench 让智能体在 Ubuntu 桌面上操作编辑器、笔记本、浏览器和终端，完成取数、特征工程、建模或可视化等任务。智能体根据屏幕截图和可选的无障碍树读取中间状态，决定下一步操作。逐题编写的脚本检查最终产物、分析结果和模型表现，允许智能体自行选择完成路径。

[![DSAgentBench: Can Agents Automate End-to-End Data-Science Workflows in Real Computer Environments? · 图 4](../../assets/papers/P86_fig4.png)](https://aclanthology.org/2026.emnlp-main.107.pdf#page=6)

> **读图**　图 4 从任务配置初始化虚拟机。智能体通过界面操作软件，最后由脚本检查产物，因此不同操作路径可以得到相同评分。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.107/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/vis-nlp/DSAgentBench) · 主主题 · [自动化数据科学与建模](#data-science) · [业务数据分析与可视化](#analytics)

---

<a id="item-p101"></a>

**[DS-Agent: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](../papers.md#p101)**

**ICML 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p101) · Paper

面对一个新的建模任务，DS-Agent 在开发阶段从 Kaggle 经验中检索相近案例，制定实验计划、运行代码并根据验证结果修改方案。部署时，它检索开发阶段积累的成功解法，按新任务改写代码。作者分别评估反复试验后的模型表现和一次生成就能完成任务的比例。

[![DS-Agent: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning · 图 3](../../assets/papers/P101_fig3.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/guo24b/guo24b.pdf#page=4)

> **读图**　图 3　开发阶段围绕案例检索、代码执行和反馈修订展开。部署阶段从已经完成的实验中选择相似解法，直接改写为新任务的代码。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v235/guo24b.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/guosyjlu/DS-Agent) · 主主题 · [自动化数据科学与建模](#data-science) · [记忆、技能与持续学习](#memory)

---

<a id="item-p102"></a>

**[AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML](../papers.md#p102)**

**ICML 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p102) · Paper

AutoML-Agent 从自然语言需求中提取数据、任务和约束，检索外部资料并拟定多套方案。数据和模型智能体先模拟数据处理和模型选择，再由操作智能体生成、运行和调试代码。论文分别检验代码能否执行、模型表现如何，以及附加约束如何影响两者。

[![AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML · 图 2](../../assets/papers/P102_fig2.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/trirat25a/trirat25a.pdf#page=4)

> **读图**　图 2　从需求校验、检索规划到数据处理和模型搜索，多个智能体分工形成实现方案。右侧的验证步骤会把不合要求的结果退回修订。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/trirat25a.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/deepauto-ai/automl-agent) · 主主题 · [自动化数据科学与建模](#data-science) · [任务规划与智能体编排](#orchestration)

---

<a id="item-p103"></a>

**[DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?](../papers.md#p103)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p103) · Paper

DSBench 收录 466 道数据分析题和 74 项数据建模任务。分析题要求结合题面、图片和电子表格找到答案，建模任务要求从竞赛文件训练模型并提交预测。作者分别按答案正确率和相对于基线及竞赛最佳成绩的表现评价两类任务，保留了跨文件推理和长上下文要求。

[![DSBench: How Far Are Data Science Agents from Becoming Data Science Experts? · 图 1](../../assets/papers/P103_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/50e9ad960ae78b741a6b4fea533f2eaf-Paper-Conference.pdf#page=2)

> **读图**　图 1　以选民人数统计为例，智能体要从题面表格查出选区编号，再用代码筛选另一份工作簿中的记录，将计数结果与答案比对。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/50e9ad960ae78b741a6b4fea533f2eaf-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/LiqiangJing/DSBench) · 主主题 · [自动化数据科学与建模](#data-science) · [业务数据分析与可视化](#analytics)

---

<a id="item-p122"></a>

**[DeepAnalyze: Agentic Large Language Models for Autonomous Data Science](../papers.md#p122)**

**ICML 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p122) · Paper

DeepAnalyze 研究如何让模型从原始文件出发，自行安排数据探索、建模和报告撰写。作者先用合成推理轨迹分别训练结构化数据理解、推理和编程，再用多轮环境交互轨迹和强化学习训练这些能力的组合。模型生成 Python 代码后，环境把执行结果传回，模型据此选择下一步操作，直至给出答案或分析报告。

[![DeepAnalyze: Agentic Large Language Models for Autonomous Data Science · 图 2](../../assets/papers/P122_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26aq/zhang26aq.pdf#page=3)

> **读图**　图 2　左侧展示两类合成轨迹如何分别支持单项能力微调和多能力强化训练。右侧以读取 CSV 为例，模型执行代码查看样本行，再根据字段和返回值决定后续分析。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/zhang26aq.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/DeepAnalyze) · 主主题 · [自动化数据科学与建模](#data-science) · [工具调用与数据探索](#exploration) · [业务数据分析与可视化](#analytics)

---

<a id="item-i17"></a>

**[Agentic data science with the Data Agent Kit](../reports.md#i17)**

报告 · Google Cloud

文章以支付欺诈复核为例，展示如何用 Data Agent Kit 将手动分析改为每日任务。智能体生成 PySpark 笔记本和 dbt 项目，开发者审核去重与关联逻辑，用有标签的交易训练随机森林。工具将 YAML 定义转成 Airflow DAG，每日导入、清洗数据并复用模型评分，将欺诈概率达到 50% 的无标签交易写入 Spanner 供人工复核。

[![Agentic data science with the Data Agent Kit · 核心图](../../assets/reports/I17.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/5_spanner_results.max-1800x1800.png)

[![](../../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit) · 主主题 · [自动化数据科学与建模](#data-science) · [任务规划与智能体编排](#orchestration)

---

<a id="item-o22"></a>

**[DeepAnalyze](../projects.md#o22)**

项目

DeepAnalyze 用 8B 模型根据研究目标和文件清单安排数据准备、建模与可视化。命令行示例中，模型分轮生成 Python 代码，程序在数据目录中执行，把输出或带出错行的异常信息作为下一轮输入。模型据此决定继续探查、修正代码或撰写报告，可将多个 CSV 和 Excel 文件纳入同一次分析。

[![DeepAnalyze · 核心图](../../assets/projects/O22.jpg)](https://raw.githubusercontent.com/ruc-datalab/DeepAnalyze/afc697a11675c59683b9f6596c3ab3b3d661182a/assets/deepanalyze.jpg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/ruc-datalab/DeepAnalyze) · 主主题 · [自动化数据科学与建模](#data-science) · [业务数据分析与可视化](#analytics) · [多源与混合数据分析](#multi-source)

---

<a id="item-b24"></a>

**[DA-Code](../benchmarks.md#b24)**

评测 · [提出论文 · EMNLP 2024](../papers.md#p85)

共 500 道数据整理、探索性分析和机器学习题。智能体按题意在 Docker 沙箱中用 Bash、Python 和 SQL 探查文件与数据库，根据执行反馈修改代码。表格须在指定列上与参考结果一致，图表须匹配数据和指定绘图属性。机器学习结果按各题指标相对基线和最佳成绩归一化到 0～1。仓库仅附 100 个样例，全量数据需另取。

[![DA-Code · 核心图](../../assets/papers/P85_fig2.png)](https://aclanthology.org/2024.emnlp-main.748.pdf#page=3)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/yiyihum/da-code) · 主主题 · [自动化数据科学与建模](#data-science) · [业务数据分析与可视化](#analytics) · [工具调用与数据探索](#exploration)

---

<a id="item-b26"></a>

**[DSAgentBench](../benchmarks.md#b26)**

评测 · [提出论文 · EMNLP 2026](../papers.md#p86)

智能体接收自然语言任务，依据截图或无障碍树操作 Ubuntu 桌面，在 VS Code 或 Jupyter 中清洗数据、查询数据库或建模，按要求保存脚本、图表或模型。评测器按题检查文件、数值误差或模型性能，分项给分。部分图表和报告通过规则检查后，再由模型评审。每题满分 1 分，论文将得分达到 0.95 的任务计为成功。

[![DSAgentBench · 核心图](../../assets/papers/P86_fig4.png)](https://aclanthology.org/2026.emnlp-main.107.pdf#page=6)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/vis-nlp/DSAgentBench) · 主主题 · [自动化数据科学与建模](#data-science) · [业务数据分析与可视化](#analytics)

---

<a id="item-o33"></a>

**[Data Agent Kit](../projects.md#o33)**

项目

Data Agent Kit 为编程智能体提供 Google 数据云技能和 MCP 工具，可按自然语言要求生成 dbt 转换、BigQuery SQL 和建模笔记本。对需要反复查看查询结果的分析，技能要求智能体在能执行单元时逐步核对输出，再决定下一步。独立文件模式下，插件先写完整笔记本，等用户运行并保存后再读取结果、定位错误。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) · 关联 · [自动化数据科学与建模](#data-science) · [业务数据分析与可视化](#analytics)

**同页相关资料**

- [InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks](#item-p11) · ICML 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p11)
- [Argo-Bench: Evaluating Data Agents on Enterprise-Scale Workflows](#item-p80) · arXiv 2026
- [EvoDS: Self-Evolving Autonomous Data Science Agent with Skill Learning and Context Management](#item-p124) · KDD 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p124)
- [InfiAgent-DABench](#item-b05)
- [Argo-Bench](#item-b18)

[↑ 返回主题导航](#top)
