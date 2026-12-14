# 学术论文 · 133

[首页](../README.md) · [系统案例](systems.md)

[2026 (66)](#group-p14) · [2025 (39)](#group-p13) · [2024 (15)](#group-p10) · [2023 (5)](#group-p07) · [2022 (1)](#group-p118) · [2021 (2)](#group-p06) · [2020 (1)](#group-p05) · [2019 (2)](#group-p03) · [2018 (1)](#group-p02) · [2017 (1)](#group-p01)

<a id="group-p14"></a>

## 2026

<a id="p14"></a>

**[BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html)**

ICLR 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p14) · Paper

BIRD-INTERACT 评测系统能否通过对话澄清含糊的数据库请求，并在执行失败后修正操作。环境由数据库、知识库和用户模拟器组成，涵盖查询以及会改变数据库状态的增删改任务。作者分别测试按指定协议交互和在预算内自主选择动作两种设置。

[![BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions · 图 3](../assets/papers/P14_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/496b549556509bbb9770bf9d335c5800-Paper-Conference.pdf#page=6)

> **读图**　图 3 中两种模式共享数据库和用户模拟器。区别在于由协议规定交互阶段，还是由智能体在预算内选择动作。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [BIRD-INTERACT](benchmarks.md#b07)

---

<a id="p15"></a>

**[Can AI Agents Answer Your Data Questions? A Benchmark for Data Agents](https://aclanthology.org/2026.emnlp-main.1872/)**

EMNLP 2026 · Paper

DAB 面向真实企业中数据分散、重复或不一致，以及关键信息藏在文本中的分析场景。作者依据六个行业的生产 Data Agent 调研构建评测，包含 104 个问题、17 个数据集和 4 种数据库管理系统，要求智能体跨源检索、转换和合并证据，并以最终答案衡量端到端能力。

[![Can AI Agents Answer Your Data Questions? A Benchmark for Data Agents · 图 1](../assets/papers/P15_fig1.png)](https://aclanthology.org/2026.emnlp-main.1872.pdf#page=2)

> **读图**　图 1 将工具调用与跨库取数分开展示。对照两幅子图，可以追踪智能体怎样把前一个库的查询结果用于下一步操作。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1872/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ucbepic/DataAgentBench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

配套实现 [DataAgentBench](projects.md#o30) · 提出评测 [Data Agent Benchmark (DAB)](benchmarks.md#b08)

---

<a id="p18"></a>

**[DSR-SQL: Dual-Schema Reasoning for Text-to-SQL and PI-MCE Optimized Schema Linking](https://aclanthology.org/2026.emnlp-main.1688/)**

EMNLP 2026 · Paper

小模型生成 SQL 时，先筛表可能漏掉关键表，保留完整库结构又会引入干扰。DSR-SQL 分别基于筛选后的库结构和完整结构生成候选查询，利用执行反馈修正，再选择或合并结果。作者还调整了表选择器的训练目标，让同一组表的不同排列得到相同处理。

[![DSR-SQL: Dual-Schema Reasoning for Text-to-SQL and PI-MCE Optimized Schema Linking · 图 2](../assets/papers/P18_fig2.png)](https://aclanthology.org/2026.emnlp-main.1688.pdf#page=3)

> **读图**　图 2 的 B 区保留两条生成路径。即使筛表器漏掉关键表，使用完整结构的分支仍可提供另一条候选查询。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1688/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p19"></a>

**[Comparison and Analysis of Value Linking in Text-to-SQL Systems [Experiments & Analysis]](https://doi.org/10.1145/3802029)**

PACMMOD (SIGMOD) 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p19) · Paper

值链接解决的问题是把用户说的值对应到数据库中实际存储的值。作者按引用识别、值检索和过滤等步骤比较现有方法，并构建 VLD-Bench，用 18 类词法或语义差异检验模型在表达变化后能否找到正确取值并生成 SQL。

[![Comparison and Analysis of Value Linking in Text-to-SQL Systems [Experiments & Analysis] · 图 1](../assets/papers/P19_fig1.png)](https://darelab.athenarc.gr/assets/pdf/value_linking.pdf#page=5)

> **读图**　图 1 把识别问题中的取值、查找库内候选和过滤候选分开。虚线框中的索引构建和候选过滤是可选步骤。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3802029) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

提出评测 [VLD-Bench](benchmarks.md#b11)

---

<a id="p20"></a>

**[From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data](https://aclanthology.org/2026.emnlp-industry.42/)**

EMNLP Industry 2026 · Paper

FLINT 面向复杂金融数据库中业务概念以不透明整数键存储、简单查询也需要多表关联的问题。系统用查找智能体将财务概念映射为参考表中的实际键值，检索专家编写的相似 SQL 模板，并沿外键链筛选相关表列，而非仅依赖名称相似度。作者用同一金融数据库上的两个数据集评测该系统，共涉及 359 个问题。

[![From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data · 图 1](../assets/papers/P20_fig1.png)](https://aclanthology.org/2026.emnlp-industry.42.pdf#page=3)

> **读图**　图 1 的两路检索分别查相似查询与参考表，随后汇合到 SQL 生成。执行报错才会沿虚线回到修订环节。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-industry.42/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p23"></a>

**[EntSQL: A Benchmark for Grounding Text-to-SQL in Long-Context Enterprise Knowledge](https://arxiv.org/abs/2606.03363)**

arXiv 2026 · Paper

企业里的指标口径、报表规则和业务术语常写在内部文档中。EntSQL 把来自五个业务领域的问题、数据库、参考 SQL 和业务说明配成中英对齐样例，要求模型从长文档中找到适用规则，再写出查询。作者用执行结果比较模型在不同知识输入条件下的表现。

[![EntSQL: A Benchmark for Grounding Text-to-SQL in Long-Context Enterprise Knowledge · 图 1](../assets/papers/P23_fig1.png)](https://arxiv.org/pdf/2606.03363#page=3)

> **读图**　图 1 从业务问题出发，将专家编写的 SQL 与证据、文档配对。后续翻译和交叉复核让中英文版本指向同一项业务要求。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.03363) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

提出评测 [EntSQL](benchmarks.md#b12)

---

<a id="p24"></a>

**[Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge](https://aclanthology.org/2026.findings-emnlp.1971/)**

Findings of EMNLP 2026 · Paper

作者构建 BIRD-Ent 和 Spider-Ent，将原有评测扩展到企业级的海量候选库表、复杂表结构和分散业务知识场景，每个问题面对超过 4,000 列的检索范围。配套 DRAG 框架分别检索表结构和业务知识，再生成 SQL，以评估模型在大规模检索与复杂查询中的表现。

[![Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge · 图 2](../assets/papers/P24_fig2.png)](https://aclanthology.org/2026.findings-emnlp.1971.pdf#page=3)

> **读图**　图 2 依次增加相似表、改写名称、把知识移入文档。三个步骤分别增加选表、识别字段和查找规则的难度。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-emnlp.1971/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

提出评测 [BIRD-Ent](benchmarks.md#b09) · 提出评测 [Spider-Ent](benchmarks.md#b10)

---

<a id="p27"></a>

**[QBridge: Bridging Natural Language and SQL via Gold Query Rewriting](https://aclanthology.org/2026.acl-long.402/)**

ACL 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p27) · Paper

QBridge 在用户问题和 SQL 之间加入一种称为 Gold Query 的结构化改写。训练时，教师模型根据参考 SQL 构造并验证改写，再训练小模型从用户问题生成这种表示。推理时，系统先核查改写，再生成 SQL，并结合执行反馈和语义一致性检查修订查询。

[![QBridge: Bridging Natural Language and SQL via Gold Query Rewriting · 图 1](../assets/papers/P27_fig1.png)](https://aclanthology.org/2026.acl-long.402.pdf#page=4)

> **读图**　图 1 上半部用参考 SQL 训练改写器。下半部展示上线后的路径，系统会先检查改写，再据此生成查询。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.402/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p28"></a>

**[SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes](https://aclanthology.org/2026.acl-long.116/)**

ACL 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p28) · Paper

仅看表结构，模型很难判断问题中的名称对应哪一列、库里如何拼写。SDE-SQL 先执行辅助 SQL，分别试查目标列和单个条件，再检查多条件组合，依据返回数据生成查询。若查询能执行却返回空集，模型会拆开子查询定位问题，再试查替代条件并修订 SQL。

[![SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes · 图 1](../assets/papers/P28_fig1.png)](https://aclanthology.org/2026.acl-long.116.pdf#page=2)

> **读图**　图 1 的两轮辅助查询先核实单项条件，再检查组合条件。执行状态决定接下来要修复报错还是排查空结果。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.116/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Lancelot-Xie/SDE-SQL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p29"></a>

**[SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL](https://aclanthology.org/2026.acl-long.1677/)**

ACL 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p29) · Paper

当问题中的名称与库内取值不同，或连接多个表时遇到同名列，SQL-TRAIL 会先执行试探性查询，再根据返回值或报错修改 SQL。作者用教师模型的多轮示范训练小模型调用数据库，再用强化学习同时奖励最终执行结果正确和在题目难度允许的轮次内完成查询。

[![SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL · 图 2](../assets/papers/P29_fig2.png)](https://aclanthology.org/2026.acl-long.1677.pdf#page=4)

> **读图**　图 2 的例子先查询部门名称，随后遇到同名列报错。模型据此修正连接时的列引用，下方给出学习这些操作的训练过程。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1677/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p30"></a>

**[MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training](https://aclanthology.org/2026.acl-long.1563/)**

ACL 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p30) · Paper

多轮查询中，一条能执行的 SQL 也可能漏掉用户在前几轮指定的条件。MTSQL-R1 先用模型自己生成并答对的轨迹做监督微调，再用过程和结果奖励训练模型。模型执行候选查询，检查返回结果，再对照历史实体与条件核验，发现冲突就修改并重新执行，最后提交本轮 SQL。

[![MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training · 图 2](../assets/papers/P30_fig2.png)](https://aclanthology.org/2026.acl-long.1563.pdf#page=3)

> **读图**　图 2 中间的对话展示了两种反馈。数据库报错帮助纠正字段名，对话记忆则用于检查修改后是否仍满足前文要求。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1563/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/taichengguo/MTSQL-R1) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p31"></a>

**[MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL](https://proceedings.mlr.press/v306/yang26dh.html)**

ICML 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p31) · Paper

面对涉及多表连接和子查询的问题，MARS-SQL 用三个智能体分担表列筛选、SQL 生成和候选验证。生成智能体通过多轮强化学习，学会执行中间查询并依据返回值或错误调整下一步。验证智能体读入问题和完整交互轨迹，按判为正确的平均概率排序，返回得分最高的轨迹中的 SQL。

[![MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL · 图 2](../assets/papers/P31_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yang26dh/yang26dh.pdf#page=3)

> **读图**　图 2 中，生成智能体与数据库的多轮交互形成多条轨迹。验证智能体比较完整轨迹，再从得分最高的一条取出 SQL。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/yang26dh.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/YangHaolin0526/MARS-SQL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

配套实现 [MARS-SQL](projects.md#o16)

---

<a id="p32"></a>

**[Beyond Static Pipelines: Learning Dynamic Workflows for Text-to-SQL](https://proceedings.mlr.press/v306/wang26eg.html)**

ICML 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p32) · Paper

SquRL 针对固定 Text-to-SQL 工作流难以同时适应简单、复杂及分布外问题的限制，训练模型在推理时从候选方法组件中动态构建工作流。作者设计规则奖励，并在每轮训练中随机屏蔽部分候选组件，鼓励模型探索不同组合，同时利用伪奖励提高训练效率。实验比较动态构建与固定工作流在常规、复杂和分布外问题上的表现。

[![Beyond Static Pipelines: Learning Dynamic Workflows for Text-to-SQL · 图 2](../assets/papers/P32_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wang26eg/wang26eg.pdf#page=5)

> **读图**　图 2 上方以固定流程为参照。下方的策略可以为不同问题选用不同组件，因此简单问题可以省去部分计算步骤。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/wang26eg.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/LLM-Cube/SquRL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p33"></a>

**[When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL](https://aclanthology.org/2026.emnlp-main.465/)**

EMNLP 2026 · Paper

交互式查询中的业务阈值、字段含义和用户意图散落在不同来源，过早提交 SQL 会把有限的交互预算花在反复试错上。PASCAL 根据缺失信息的需求程度和获取成本，先提供数据库结构、检索知识库，再向用户确认剩余歧义。重复报错会触发换源或追问，后续问题可复用上一阶段的证据和成功查询。

[![When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL · 图 2](../assets/papers/P33_fig2.png)](https://aclanthology.org/2026.emnlp-main.465.pdf#page=4)

> **读图**　图 2 中，控制器既决定下一步从哪里取证，也保留成功的查询。用户追问时，已有查询可成为新一轮的起点。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.465/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/authurlord/PASCAL_Release) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p34"></a>

**[PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents](https://aclanthology.org/2026.findings-acl.1286/)**

Findings of ACL 2026 · Paper

PV-SQL 处理两类常见错误，一类是误解数据库中的取值，另一类是生成 SQL 时遗漏问题中的要求。智能体先试查少量记录，确认名称缩写、字段含义等信息，再结合规则提取的约束生成 SQL。验证器检查语法、执行结果和对应的 SQL 结构，把报错或遗漏的约束交给模型逐轮修订。

[![PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents · 图 2](../assets/papers/P34_fig2.png)](https://aclanthology.org/2026.findings-acl.1286.pdf#page=5)

> **读图**　图 2 的试查已确认加州缩写和延迟发货的定义，验证器仍发现年份条件缺失。查准字段值与覆盖全部要求是两项独立检查。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-acl.1286/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/magic-YuanTian/PV-SQL) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p35"></a>

**[GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL](https://aclanthology.org/2026.acl-long.837/)**

ACL 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p35) · Paper

一条能运行的 SQL 也可能把筛选已有平均分误写成重新计算平均分。GBV-SQL 将问题拆解后生成查询，再把 SQL 反译成自然语言，逐项对照用户原意。验证器结合执行结果在初稿和修订稿中择一，检查器再修复格式与执行错误。作者还审查了 Spider 和 BIRD 中的问题、标准 SQL 和数据库错误对评分的影响。

[![GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL · 图 2](../assets/papers/P35_fig2.png)](https://aclanthology.org/2026.acl-long.837.pdf#page=2)

> **读图**　图 2 把反译后的语义比较放在执行检查之前。前一步决定保留哪份草稿，后一步处理格式或执行问题。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.837/) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p37"></a>

**[ROSE: An Intent-Centered Evaluation Metric for NL2SQL](https://aclanthology.org/2026.acl-long.257/)**

ACL 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p37) · Paper

预测 SQL 与参考 SQL 的执行结果可能碰巧一致，也可能因问题有多种合理解释而不同。ROSE 在结果不同时先让模型独立判断预测查询能否回答问题，再用参考查询质疑获认可的答案。结果相同时直接进入质疑环节。它给出二元评分，还能标记疑似参考查询错误和问题歧义。

[![ROSE: An Intent-Centered Evaluation Metric for NL2SQL · 图 1](../assets/papers/P37_fig1.png)](https://aclanthology.org/2026.acl-long.257.pdf#page=4)

> **读图**　图 1 的红线先独立判断预测查询，再用参考查询质疑判断。蓝线对应执行结果相同的情形，仍要经过质疑环节。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.257/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/CedricPei/ROSE) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p39"></a>

**[OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision](https://doi.org/10.14778/3801059.3801074)**

PVLDB 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p39) · Paper

只有问题和标准 SQL 的训练样本，难以教会模型如何筛选字段和比较候选查询。OpenSQL 从这些样本合成表列选择、不同 SQL 写法和候选比较的训练数据。推理时，模型先筛表再细查字段，按公用表表达式、子查询和普通查询等写法生成候选，逐对检查子句和语义，选出最终 SQL。

[![OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision · 图 1](../assets/papers/P39_fig1.png)](https://www.vldb.org/pvldb/vol19/p1628-li.pdf#page=3)

> **读图**　图 1 上方把多种 SQL 写法送入两两比较，下方标明各环节的训练样本来源。两部分对照可看出比较器怎样获得监督信号。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3801059.3801074) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/OpenSQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p41"></a>

**[Learning to Retrieve: Dual-Level Long-Term Memory for Text-to-SQL Agents](https://aclanthology.org/2026.emnlp-main.1986/)**

EMNLP 2026 · Paper

交互式查询开始时，智能体需要确定整体策略，执行中则要根据刚收到的数据库反馈选择下一步。MERIT 在任务开始时检索历史任务经验，每轮再用当前查询、上一步动作和观察结果检索操作片段。两层都先按相似度召回，再由各自的选择器挑出提示，分别用最终任务结果和过程奖励训练。

[![Learning to Retrieve: Dual-Level Long-Term Memory for Text-to-SQL Agents · 图 2](../assets/papers/P41_fig2.png)](https://aclanthology.org/2026.emnlp-main.1986.pdf#page=4)

> **读图**　图 2 中，两层记忆更新的时机不同。任务层在起点读、终点写，操作层随每轮反馈更新，对应的奖励也分为最终结果与过程表现。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1986/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/YiboWANG214/MERIT) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

配套实现 [MERIT](projects.md#o29)

---

<a id="p42"></a>

**[AgentSM: Semantic Memory for Agentic Text-to-SQL](https://arxiv.org/abs/2601.15709)**

arXiv 2026 · Paper

AgentSM 针对同一数据库上的查询智能体反复查表、试查和验证的问题，将既有或离线合成的执行轨迹整理为可解释、可复用的结构化程序，而非仅保存原始对话或操作日志。智能体利用这些语义记忆指导后续的库表探索、查询执行及验证，减少重复交互，并在 Spider 2.0 上评估准确率、Token 用量和轨迹长度。

[![AgentSM: Semantic Memory for Agentic Text-to-SQL · 图 3](../assets/papers/P42_fig3.png)](https://arxiv.org/pdf/2601.15709#page=4)

> **读图**　图 3 左侧把历史轨迹拆段保存，右侧先检索同库经验，再进行本轮表列匹配。复用的操作仍需在当前问题下执行和验证。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2601.15709) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p48"></a>

**[Text-to-SQL in the Era of Large Language Models: A Survey of Reasoning-Centric and Efficiency-Centric Approaches](https://www.mdpi.com/2079-9292/15/21/5003)**

Electronics 2026 · Paper

这篇综述按研究目标将大模型 Text-to-SQL 方法分为两类。一类改进问题理解、表列匹配、候选搜索和验证，另一类研究如何在数据、算力或部署约束下获得和使用这些能力。作者对照文献中的准确率和资源报告，说明比较系统时应核对模型、数据划分、候选预算以及是否计入重试和验证开销。

[![Text-to-SQL in the Era of Large Language Models: A Survey of Reasoning-Centric and Efficiency-Centric Approaches · 图 4](../assets/papers/P48_fig4.png)](https://mdpi-res.com/d_attachment/electronics/electronics-15-05003/article_deploy/electronics-15-05003.pdf#page=11)

> **读图**　图 4 左侧按推理任务组织方法，右侧按资源开销组织方法。对照两侧可同时考察候选搜索的收益和计算代价。

[![](../assets/icons/file.svg) 论文原文](https://www.mdpi.com/2079-9292/15/21/5003) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p49"></a>

**[Holmes-SQL: Benchmarking LLM Agents on Evidence-Aware Investigative Reasoning over Structured Databases](https://aclanthology.org/2026.emnlp-main.1267/)**

EMNLP 2026 · Paper

Holmes-SQL 用虚构案件测试智能体能否根据已有线索决定下一步查什么，并权衡不同记录的证明力。智能体只拿到案情片段和表结构，需要多轮执行 SQL，还原现场、确认受害者和嫌疑人，最后提交作案者编号。评测分别记录查询错误、证据召回、案件解答和误指无辜者的情况。

[![Holmes-SQL: Benchmarking LLM Agents on Evidence-Aware Investigative Reasoning over Structured Databases · 图 2](../assets/papers/P49_fig2.png)](https://aclanthology.org/2026.emnlp-main.1267.pdf#page=5)

> **读图**　图 2 从案件脚本同时生成数据库记录和评分依据。证据清单可用来检查调查过程，即使最终答案错误，也能看出遗漏了哪些线索。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1267/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/anpc849/Holmes-SQL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p50"></a>

**[JudgeSQL: Reasoning over SQL Candidates with Weighted Consensus Tournament](https://aclanthology.org/2026.emnlp-main.1880/)**

EMNLP 2026 · Paper

同一问题生成多条 SQL 后，出现次数最多的结果也可能答错。JudgeSQL 按执行结果分组，每组抽一条代表查询，由经过推理蒸馏和强化学习的评判模型结合问题、模式和返回结果进行双向两两比较。系统将各组胜场数乘以组内候选数，返回得分最高组的代表 SQL。

[![JudgeSQL: Reasoning over SQL Candidates with Weighted Consensus Tournament · 图 2](../assets/papers/P50_fig2.png)](https://aclanthology.org/2026.emnlp-main.1880.pdf#page=4)

> **读图**　图 2 先把同一结果的候选合并，每组只派一条查询参与比较。组内候选数在最后计算加权胜场时才起作用。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1880/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Jiayuan-Bai/JudgeSQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p52"></a>

**[Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs](https://arxiv.org/abs/2605.21027)**

arXiv 2026 · Paper

企业限制直接访问数据库时，Analytic Agent 通过已有分析 API 回答指标查询和趋势分析问题。它从用户有权访问的组织目录中匹配团队或部门，选择接口，用日期函数处理时间范围，再构造和校验请求。系统将返回值整理成表格，按需生成图表，并按企业策略隐藏敏感信息。

[![Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs · 图 2](../assets/papers/P52_fig2.png)](https://arxiv.org/pdf/2605.21027#page=2)

> **读图**　图 2 中，请求校验失败会退回接口选择步骤。通过校验的请求才会进入取数与绘图流程。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2605.21027) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p53"></a>

**[A Semantic-Layer-Mediated Agent for Natural Language to SQL over Heterogeneous Enterprise Databases](https://arxiv.org/abs/2606.31041)**

arXiv 2026 · Paper

QUVI 面向物理表众多、字段含义不透明且 SQL 方言不同的企业数据库，将业务意图与物理执行分离。智能体先在人工维护的语义层上构造语义模型查询（SMQ），由确定性引擎编译为目标方言的 SQL；再检查、组合这些 SQL 并补写复杂分析逻辑，交给目标数据库执行。系统支持 SQLite、BigQuery 和 Snowflake 等后端。

[![A Semantic-Layer-Mediated Agent for Natural Language to SQL over Heterogeneous Enterprise Databases · 图 1](../assets/papers/P53_fig1.png)](https://arxiv.org/pdf/2606.31041#page=2)

> **读图**　图 1 将语义层编译、查询路由和结果提交分开。编译器提供 SQL 片段，智能体还需补全最终查询，执行后再提交结果。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.31041) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p58"></a>

**[From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents](https://arxiv.org/abs/2612.16865)**

arXiv 2026 · Paper

FDABench2 将共享数据和业务知识的分析问题排成任务序列，考察智能体能否复用操作步骤、把学到的知识用于新问题，以及在数据或规则改变后区分新旧口径。作者根据匿名企业反馈组织公开数据，用参考程序和专家复核任务。评测让智能体带着不同的历史经验回答同一问题，比较正确率、工具调用量和成本。

[![From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents · 图 2](../assets/papers/P58_fig2.png)](https://arxiv.org/pdf/2612.16865#page=4)

> **读图**　图 2 上半部说明关联任务如何构造和验证，下半部对照答案与操作轨迹。可分别检查正确率是否提升、工具调用是否减少。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.16865) · [![](../assets/icons/github.svg) 官方代码](https://github.com/fdabench/FDABench2) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [FDABench2](benchmarks.md#b13)

---

<a id="p59"></a>

**[Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](https://arxiv.org/abs/2612.10222)**

arXiv 2026 · Paper

字节跳动以版本化领域知识定义证据、计划和结果三类契约，分别检查诊断依据是否充分、分析计划是否合法以及任务是否真正完成。系统按检查结果补取证据或修订计划，必要时由人授权操作；分析任务中，模型使用 Pacta 领域语言表达计划，编译器依据受信任的指标、维度和统计粒度定义确定性生成 SQL，最终以结果条件判断任务是否完成。

[![Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes · 图 1](../assets/papers/P59_fig1.png)](https://arxiv.org/pdf/2612.10222#page=5)

> **读图**　图 1 中的检查状态决定下一步是补充证据、修改计划还是结束。虚线回路标出了允许重试的位置。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.10222) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [数据管理](topics/management.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p60"></a>

**[FINCH 2.0: Knowing When Not to Answer in Conversational Financial Text-to-SQL](https://arxiv.org/abs/2612.14463)**

arXiv 2026 · Paper

FINCH 2.0 用合成金融数据库和多轮对话评测模型何时应生成 SQL、追问或拒答。规划器先固定各轮的正确动作、现象标签和上下文依赖，再由语言模型编写对话，经自动校验和专家抽检。基准分别衡量动作选择、查询结果和扰动前后的一致表现，揭示模型在哪些歧义或跨轮指代下容易直接作答。

[![FINCH 2.0: Knowing When Not to Answer in Conversational Financial Text-to-SQL · 图 1](../assets/papers/P60_fig1.png)](https://arxiv.org/pdf/2612.14463#page=2)

> **读图**　图 1 按轮次列出对话动作和参考查询。对照用户省略或改写的内容，可以看出哪些条件应从上一轮继承。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.14463) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

提出评测 [FINCH 2.0](benchmarks.md#b14)

---

<a id="p61"></a>

**[Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL](https://arxiv.org/abs/2612.11688)**

arXiv 2026 · Paper

检索漏表时，模型仍可能写出未展示的表名或使用未提供的标识符，得到与参考查询一致的结果。GEX 在执行匹配的基础上检查表名来源、标识符重映射后的结果和自然键常量的依据。作者固定检索到的表，在改名和重映射后的数据库副本上重新生成查询，比较哪种分数更能预测迁移表现。

[![Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL · 图 1](../assets/papers/P61_fig1.png)](https://arxiv.org/pdf/2612.11688#page=7)

> **读图**　图 1 固定一次检索结果，再分别在原库和重映射副本上生成查询。两次表现的差异有助于判断模型是否依赖记住的标识符。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.11688) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p62"></a>

**[SQLConsensus: Confidence Estimation in Text-to-SQL from Structural and Execution Agreement](https://arxiv.org/abs/2612.05176)**

arXiv 2026 · Paper

SQL 即使返回看似合理的结果，也可能误解了问题。SQLConsensus 为原始预测再采样多条查询，统计有多少条复现其执行结果，并只在这些查询之间比较子句结构。系统结合模型逐项核对原始 SQL 与问题的结果给出置信分数，供使用者优先复查低分预测。

[![SQLConsensus: Confidence Estimation in Text-to-SQL from Structural and Execution Agreement · 图 2](../assets/papers/P62_fig2.png)](https://arxiv.org/pdf/2612.05176#page=9)

> **读图**　图 2 中，只有复现原结果的四条候选进入结构比较。其余候选会影响结果一致性分数，但不参与子句对照。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.05176) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ldi-kyunghee/SQLConsensus) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p63"></a>

**[What Does Tool Ablation Measure? A Text-to-SQL Agent Study](https://arxiv.org/abs/2611.41327)**

arXiv 2026 · Paper

工具消融可能同时移除工具的执行能力和它提供的信息渠道，因而无法区分二者的贡献。作者以语义层 SQL 翻译器为例，引入只返回物理字段映射、不执行翻译的只读替代工具，并与保留或移除翻译器的条件对比。实验表明，执行功能与信息获取的贡献可能方向相反，直接消融可能掩盖这一差异。

[![What Does Tool Ablation Measure? A Text-to-SQL Agent Study · 图 2](../assets/papers/P63_fig2.png)](https://arxiv.org/pdf/2611.41327#page=7)

> **读图**　图 2 加入只返回映射的对照组。将它分别与完整工具和移除工具的情形比较，可以分辨字段信息与翻译功能各自的作用。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.41327) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p64"></a>

**[Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL](https://arxiv.org/abs/2611.38183)**

arXiv 2026 · Paper

把问题拆成子问题再组合 SQL，能否提高查询准确率？作者固定数据库、表结构上下文和最终验证流程，比较直接生成、选择性分解和默认分解。试验中，分解解决了部分直接生成失败的问题，也引入了新错误，整体准确率未显著提高，推理耗时增加。

[![Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL · 图 1](../assets/papers/P64_fig1.png)](https://arxiv.org/pdf/2611.38183#page=3)

> **读图**　图 1 的两条路径从相同上下文出发，在验证前重新汇合。这样可把中间是否拆分问题作为比较重点。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.38183) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p65"></a>

**[CAPER: Clause-Aligned Process Supervision for Text-to-SQL](https://arxiv.org/abs/2606.03327)**

arXiv 2026 · Paper

查询执行结果只能说明整条 SQL 是否答对，很难据此找出出错的子句。CAPER 在语法树上给正确查询注入错误，也尝试修复失败查询中最早出现偏差的子句，用这些改动构造子句级偏好数据。训练出的 CAPER-9B 能定位可疑子句，为生成模型提供过程奖励，也能给候选查询排序。

[![CAPER: Clause-Aligned Process Supervision for Text-to-SQL · 图 2](../assets/papers/P65_fig2.png)](https://arxiv.org/pdf/2606.03327#page=3)

> **读图**　图 2 从成功与失败轨迹提取子句级信号。训练出的奖励模型评价中间步骤，执行结果则负责评价整条查询。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.03327) · [![](../assets/icons/github.svg) 官方代码](https://github.com/banrichard/RL-NL2SQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p66"></a>

**[DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping](https://neurips.cc/virtual/2026/poster/155455)**

NeurIPS 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p66) · Paper

训练 SQL 诊断模型时，给整段回答同一个奖励可能让正确判断和错误理由一起得到强化。DiagSQL 把回答拆成格式、正误标签、错误类型与理由等片段，分别给对应词元分配奖励，并根据错误共现关系调整评分。验证器输出结构化诊断，供上游模型修订 SQL。

[![DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping · 图 3](../assets/papers/P66_fig3.png)](https://neurips.cc/virtual/2026/poster/155455)

> **读图**　图 3 左侧展示验证器怎样把诊断结果交还生成器。右侧将标签、错误类别和理由分别打分，避免正确的标签掩盖错误的解释。

[![](../assets/icons/file.svg) 论文原文](https://neurips.cc/virtual/2026/poster/155455) · [![](../assets/icons/github.svg) 官方代码](https://github.com/MrBlankness/DiagSQL) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

配套实现 [DiagSQL](projects.md#o36)

---

<a id="p67"></a>

**[BIRD-RL: Scaling Agentic Reinforcement Learning over Stateful Data-Centric Environments](https://arxiv.org/abs/2610.29426)**

arXiv 2026 · Paper

BIRD-RL 研究如何在数据库状态会随操作改变的环境中训练智能体。系统采用轨迹级持久执行基础设施，在隔离不同训练轨迹数据库状态的同时安全复用数据库副本，并通过四阶段强化学习课程交替训练基础推理和基于交互反馈的探索能力。作者在 BIRD-CRITIC 等任务上评测 SQL 调试和生成能力。

[![BIRD-RL: Scaling Agentic Reinforcement Learning over Stateful Data-Centric Environments · 图 1](../assets/papers/P67_fig1.png)](https://arxiv.org/pdf/2610.29426#page=2)

> **读图**　图 1 左侧逐步引入交互训练，右侧说明数据库副本如何分配和恢复。同一轨迹可以观察自己的改动，后续轨迹从恢复后的状态开始。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2610.29426) · [![](../assets/icons/github.svg) 官方代码](https://github.com/bird-bench/BIRD-RL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p68"></a>

**[Closing the Reflection Gap: A Free Calibration Bonus for Agentic RL](https://arxiv.org/abs/2606.14211)**

arXiv 2026 · Paper

RefGRPO 研究智能体获得工具反馈后仍可能错误判断自身答案的反思偏差。训练时将智能体的自我判断与真实任务结果比较，判断一致便获得额外校准奖励，并动态调整奖励权重。该机制不需要额外的奖励模型、模型裁判或人工标注，旨在同时改善任务表现与自我判断的准确性。

[![Closing the Reflection Gap: A Free Calibration Bonus for Agentic RL · 图 1](../assets/papers/P68_fig1.png)](https://arxiv.org/pdf/2606.14211#page=1)

> **读图**　图 1 的四格把答案对错与自评对错分开。即使查询答错，只要模型准确识别了错误，仍能获得自评奖励。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.14211) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p69"></a>

**[Be CARE-ful with Text-to-SQL Benchmarks](https://neurips.cc/virtual/2026/poster/139633)**

NeurIPS 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p69) · Paper

数据库智能体即使返回了正确结果，也可能忽略并发修改、超越权限、破坏业务规则或占用过多资源。CAREFUL 在可复现的数据库环境中设置这四类任务，记录用户、智能体与数据库之间的完整交互。评测器检查操作结果、数据库状态、运行时间和后续核验回答，分别报告全部要求都满足的任务比例和可获部分分数的综合得分。

[![Be CARE-ful with Text-to-SQL Benchmarks · 图 1](../assets/papers/P69_fig1.png)](https://neurips.cc/virtual/2026/poster/139633)

> **读图**　图 1 上半部对照已有评测的覆盖范围。下半部沿整段交互检查约束，再分别统计完全通过的任务和只满足部分要求的任务。

[![](../assets/icons/file.svg) 论文原文](https://neurips.cc/virtual/2026/poster/139633) · [![](../assets/icons/github.svg) 官方代码](https://github.com/haonanw98/careful-bench) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [CAREFUL](benchmarks.md#b15)

---

<a id="p73"></a>

**[MSI-SQL: Unleashing Data Potential of Large Language Models for Text-to-SQL via Multi-Task Self-Iterative Generation](https://aclanthology.org/2026.findings-emnlp.2390/)**

Findings of EMNLP 2026 · Paper

单轮采样难以为复杂查询生成正确的训练样本。MSI-SQL 反复采样、执行并筛选结果与参考 SQL 一致的样本，每轮从初始模型重新训练，同时让模型学习补全被遮蔽的表名和连接条件。推理时再对模型自己的候选做遮蔽和补全，按候选间执行结果的相似度选出最终 SQL。

[![MSI-SQL: Unleashing Data Potential of Large Language Models for Text-to-SQL via Multi-Task Self-Iterative Generation · 图 1](../assets/papers/P73_fig1.png)](https://aclanthology.org/2026.findings-emnlp.2390.pdf#page=3)

> **读图**　图 1 右侧区分了两种补全任务。训练时可遮蔽参考查询，推理时只能从模型自己的候选出发，再根据结果相似度投票。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-emnlp.2390/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p74"></a>

**[QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report)](https://arxiv.org/abs/2607.11019)**

arXiv 2026 · Paper

QwenPaw-Data 将企业数据分析拆分为三个协作子系统：DataBridge 以元数据图、知识图和执行轨迹图提供业务语义与证据；Skill-Hub 将专家分析方法封装成可复用、可验证的技能；Host 在可控运行环境中组织执行并保存分析产物。系统将语义、方法、轨迹和反馈持续沉淀回知识资产，支撑后续分析任务，作者在阿里巴巴内部场景及公开评测中验证该架构。

[![QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report) · 图 1](../assets/papers/P74_fig1.png)](https://arxiv.org/pdf/2607.11019#page=7)

> **读图**　图 1 中，DataBridge 提供证据，Skill-Hub 提供分析方法。Host 负责调度两者，并在流程中断后恢复执行。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2607.11019) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p75"></a>

**[A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark](https://arxiv.org/abs/2609.04641)**

arXiv 2026 · Paper

企业系统把工单等对象存成嵌套字段，并通过多种关系连接，生成 SQL 时容易漏表或重复计数。作者构建 DevRev NL2SQL 基准，并设计每次只生成一条候选 SQL 的智能体。它按需读取子字段信息，执行前检查连接和聚合粒度，失败后根据错误类型与尝试记录补查表结构或修正查询。

[![A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark · 图 1](../assets/papers/P75_fig1.png)](https://arxiv.org/pdf/2609.04641#page=5)

> **读图**　图 1 先区分离线目录整理和在线生成。沿在线流程的反馈箭头，可以看出哪些错误需要重新读取更多字段信息。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2609.04641) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

提出评测 [DevRev NL2SQL](benchmarks.md#b20)

---

<a id="p76"></a>

**[APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL](https://doi.org/10.1145/3770855.3818075)**

KDD 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p76) · Paper

表名和字段说明难以确定实际存储格式时，APEX-SQL 先把问题写成逻辑计划，筛出候选字段并并行试查，核实列的作用和跨表连接关系。生成查询时，系统按计划涉及的操作检索检查事项，例如排序前检查空值。智能体根据试查结果调整计划、生成候选并确认 SQL。

[![APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL · 图 2](../assets/papers/P76_fig2.png)](https://arxiv.org/pdf/2602.16720#page=4)

> **读图**　图 2 上半部用逻辑计划指导表列探查，下半部根据具体操作检索编写提示，再用试查证据核对最终 SQL。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818075) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Tencent/APEX-SQL-Project) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

配套实现 [APEX-SQL](projects.md#o26)

---

<a id="p77"></a>

**[PExA: Parallel Exploration Agent for Complex Text-to-SQL](https://aclanthology.org/2026.acl-short.48/)**

ACL 2026 · Paper

为减少复杂查询逐步探查数据库的等待时间，PExA 把用户问题拆成可独立验证的测试项，并行生成和执行短 SQL。规划器根据返回内容决定是否还需补测，生成器再依据已验证的测试结果合成完整查询。系统执行最终 SQL，并将其反译成自然语言核对原问题。

[![PExA: Parallel Exploration Agent for Complex Text-to-SQL · 图 1](../assets/papers/P77_fig1.png)](https://aclanthology.org/2026.acl-short.48.pdf#page=3)

> **读图**　图 1 中，短查询的结果先回到规划器，由它决定是否补测。完整 SQL 还需经过执行和语义核对。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-short.48/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p78"></a>

**[UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data](https://aclanthology.org/2026.acl-long.1556/)**

ACL 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p78) · Paper

UniDataBench 从行业报告提取分析结论，合成保留相应趋势的跨来源数据，评测智能体能否重新发现这些趋势并写出分析摘要。配套的 ReActInsight 根据字段名称、类型和样例值寻找数据间的连接关系，把业务目标拆成子问题。它在沙箱中执行和修正 SQL 或 Python 代码，再依据图表和计算结果汇总发现。

[![UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data · 图 3](../assets/papers/P78_fig3.png)](https://aclanthology.org/2026.acl-long.1556.pdf#page=6)

> **读图**　图 3 用销售下滑展示分析顺序。先定位跨来源关联，再分解问题、执行代码，最后把计算结果和图表写入结论。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1556/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [UniDataBench](benchmarks.md#b21)

---

<a id="p79"></a>

**[DataSpace: Benchmarking Data Agents for Verifiable Analytics over Heterogeneous Workspaces](https://arxiv.org/abs/2608.03451)**

arXiv 2026 · Paper

DataSpace 要求智能体在同一工作区的数据库、文件、文档和视频中定位分析所需的信息，提交包含全部结果的 CSV 表。作者从可执行的 Text-to-SQL 任务出发，转换语言、抽样关联记录并将证据分布到不同载体，经专家复核后固定答案。评测器按任务指定的类型、精度和行序规则核对整张表。

[![DataSpace: Benchmarking Data Agents for Verifiable Analytics over Heterogeneous Workspaces · 图 2](../assets/papers/P79_fig2.png)](https://arxiv.org/pdf/2608.03451#page=4)

> **读图**　图 2 从已有 SQL 任务生成多种载体中的证据。复核后同时得到智能体可见的工作区，以及评分器使用的答案表和判分配置。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2608.03451) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DataSpace) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

配套实现 [DataSpace](projects.md#o31) · 提出评测 [DataSpace](benchmarks.md#b19)

---

<a id="p80"></a>

**[Argo-Bench: Evaluating Data Agents on Enterprise-Scale Workflows](https://arxiv.org/abs/2610.02122)**

arXiv 2026 · Paper

Argo-Bench 模拟纽约外卖平台，把订单、结算等业务记录写入企业数据仓库，将模拟器中的欺诈标签和后续经营结果留给评分器使用。智能体只能通过给定时点前的仓库数据还原业务事实，借助 SQL 和 Python 提交预测、预算分配等决策。评分器根据隐藏状态和模拟后果打分，每项任务另有可执行的参考解。

[![Argo-Bench: Evaluating Data Agents on Enterprise-Scale Workflows · 图 1](../assets/papers/P80_fig1.png)](https://arxiv.org/pdf/2610.02122#page=2)

> **读图**　图 1 下半部以预测为例。智能体只能访问截至四月底的数据，评分器可用五月的实际结果衡量预测质量。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2610.02122) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TextQLLabs/Argo-Bench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [Argo-Bench](benchmarks.md#b18)

---

<a id="p81"></a>

**[TSSDA: An Autonomous Agent for Constructing a Time-Series Text-to-SQL Benchmark](https://arxiv.org/abs/2611.02132)**

arXiv 2026 · Paper

时序查询的时间窗口、采样间隔和算子组合相互约束，直接套用已有查询容易产生重复或无效样本。TSSDA 把语法和语义依赖组织成生成步骤，根据已有样本分布和执行反馈调整下一步选择，并在相似的时序条件下复用生成经验。作者据此构建 TERN，将问句与时序 SQL 配对，分基础、标准和分析三档评测。

[![TSSDA: An Autonomous Agent for Constructing a Time-Series Text-to-SQL Benchmark · 图 2](../assets/papers/P81_fig2.png)](https://arxiv.org/pdf/2611.02132#page=4)

> **读图**　图 2 将工业数据结构和语法约束转换成可选步骤。执行反馈与历史经验共同影响下一步选用哪种时序操作。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.02132) · [![](../assets/icons/github.svg) 官方代码](https://github.com/chris265100/TSSDA) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

提出评测 [TERN](benchmarks.md#b17)

---

<a id="p82"></a>

**[ABISS: Evaluating Text-to-SQL Systems Through Agent Interaction](https://arxiv.org/abs/2607.23340)**

arXiv 2026 · Paper

ABISS 面向有歧义或无法回答的自然语言数据库请求，提出八类问题分类，并通过多智能体生成和分阶段校验构建评测样例。智能体与掌握隐藏意图的模拟用户多轮交互，可选择追问、提交 SQL 或说明无法作答的原因。作者发现，模型的重要失误是未能识别歧义便直接作答；获得缺失信息后，SQL 准确率更接近预先提供信息的设置。

[![ABISS: Evaluating Text-to-SQL Systems Through Agent Interaction · 图 2](../assets/papers/P82_fig2.png)](https://arxiv.org/pdf/2607.23340#page=5)

> **读图**　图 2 左侧构造并验证问题，右侧展示评测时的交互。隐藏意图由模拟用户掌握，系统要通过提问获得所需信息。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2607.23340) · [![](../assets/icons/github.svg) 官方代码](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [ABISS](benchmarks.md#b16)

---

<a id="p83"></a>

**[A Survey of Data Agents: Emerging Paradigm or Overstated Hype?](https://arxiv.org/abs/2510.23587)**

arXiv 2026 · Paper

这篇综述借鉴自动驾驶的分级思路，按人和智能体承担的决策、执行与监督责任，将数据智能体从 L0 人工操作到 L5 完全自主分成六级。作者梳理数据管理、准备和分析中的专用及综合系统，重点讨论 L2 的既定流程执行如何迈向 L3 的自主流程编排，并展望更主动、能提出新方法的数据智能体。

[![A Survey of Data Agents: Emerging Paradigm or Overstated Hype? · 图 1](../assets/papers/P83_fig1.png)](https://arxiv.org/pdf/2510.23587#page=1)

> **读图**　图 1 中间按决策与执行职责划分等级。向上对照数据任务、向下对照模型和数据源，可区分任务类型与自主程度。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2510.23587) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

技术文档 [Awesome Data Agents](resources.md#w18)

---

<a id="p84"></a>

**[Data Agents: Levels, State of the Art, and Open Problems](https://arxiv.org/abs/2602.04261)**

SIGMOD 2026 · Paper

这篇教程按谁决定目标、安排步骤和承担监督责任，将数据智能体的自主性划分为 L0 至 L5。作者用数据库诊断、数据准备、查询和报告生成等案例，说明系统如何从提供建议发展到执行人工设计的流程，再到尝试在人类监督下自行规划。主动发现任务的 L4 和能提出并验证新方法的 L5 属于作者展望的研究方向。

[![Data Agents: Levels, State of the Art, and Open Problems · 图 1](../assets/papers/P84_fig1.png)](https://arxiv.org/pdf/2602.04261#page=1)

> **读图**　图 1 沿自主等级排列不同任务中的人机分工。横向比较同一任务，可以追踪人从设计步骤到监督执行的角色变化。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2602.04261) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

技术文档 [Awesome Data Agents](resources.md#w18)

---

<a id="p86"></a>

**[DSAgentBench: Can Agents Automate End-to-End Data-Science Workflows in Real Computer Environments?](https://aclanthology.org/2026.emnlp-main.107/)**

EMNLP 2026 · Paper

DSAgentBench 让智能体在 Ubuntu 桌面上操作编辑器、笔记本、浏览器和终端，完成取数、特征工程、建模或可视化等任务。智能体根据屏幕截图和可选的无障碍树读取中间状态，决定下一步操作。逐题编写的脚本检查最终产物、分析结果和模型表现，允许智能体自行选择完成路径。

[![DSAgentBench: Can Agents Automate End-to-End Data-Science Workflows in Real Computer Environments? · 图 4](../assets/papers/P86_fig4.png)](https://aclanthology.org/2026.emnlp-main.107.pdf#page=6)

> **读图**　图 4 从任务配置初始化虚拟机。智能体通过界面操作软件，最后由脚本检查产物，因此不同操作路径可以得到相同评分。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.107/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/vis-nlp/DSAgentBench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [DSAgentBench](benchmarks.md#b26)

---

<a id="p87"></a>

**[DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning](https://doi.org/10.1145/3786640)**

SIGMOD 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p87) · Paper

用户说的业务术语可能与数据库中的字段名或编码不同。DIVER 把问题拆成子句，逐轮调用工具查询表结构和实际取值，把推测与查到的事实分开记录。它将核实后的字段、取值和计算规则整理成长短两种提示，供下游模型生成 SQL。作者在 BIRD 等数据集上比较了不同提示和模型的执行准确率。

[![DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning · 图 5](../assets/papers/P87_fig5.png)](https://arxiv.org/pdf/2602.12064#page=4)

> **读图**　图 5　问题先拆成子句，查找助手依据工具反馈决定下一次探查。证据助手汇总已核实的事实，生成适配下游模型的提示。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3786640) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p89"></a>

**[DPC: Training-Free Text-to-SQL Candidate Selection via Dual-Paradigm Consistency](https://aclanthology.org/2026.acl-long.313/)**

ACL 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p89) · Paper

DPC 先在原库执行候选 SQL，按结果分组，从主要分歧中选出一对候选。智能体裁剪表结构并生成能暴露两条查询逻辑差异的测试数据，再独立编写 Python 代码解题。系统在同一小库上比较 SQL 和 Python 的输出，据此选择候选。作者在 BIRD 和 Spider 上比较了它与投票等选择方法。

[![DPC: Training-Free Text-to-SQL Candidate Selection via Dual-Paradigm Consistency · 图 2](../assets/papers/P89_fig2.png)](https://aclanthology.org/2026.acl-long.313.pdf#page=4)

> **读图**　图 2　先从执行结果不同的候选组中选出代表，再构造区分两者的小库。SQL 与 Python 分别运行，输出经归一化和匹配后用于评分。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.313/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DPC) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p90"></a>

**[Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards](https://doi.org/10.14778/3796195.3796206)**

PVLDB 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p90) · Paper

作者请 SQL 专家复核 BIRD Mini-Dev 和 Spider 2.0-Snow 的问题、数据库与参考查询，并在 BIRD 开发集的一个子集上修订标注。对同一批智能体重新评分后，部分系统的相对排名发生变化。论文还提出 SAR-Agent，让智能体执行核验查询、生成诊断报告，再由人工判断和修订有争议的样例。

[![Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards · 图 4](../assets/papers/P90_fig4.png)](https://www.vldb.org/pvldb/vol19/p931-jin.pdf#page=4)

> **读图**　图 4　SAR-Agent 以查询结果支持诊断。专家复查争议样例，标注员修订后重新提交检查，直到得到确认。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3796195.3796206) · [![](../assets/icons/github.svg) 官方代码](https://github.com/uiuc-kang-lab/text_to_sql_benchmarks) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p92"></a>

**[ST-Raptor: LLM-Powered Semi-Structured Table Question Answering](https://doi.org/10.1145/3769829)**

SIGMOD 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p92) · Paper

面对多层表头或跨行跨列的表格，直接转成关系表可能丢失单元格的上下文。ST-Raptor 把表头与数据之间的层级关系编码成树，将问题拆成可执行的树操作，再从相关单元格生成答案。验证器检查执行过程，并尝试从答案反向重建问题，判断结果是否可靠。

[![ST-Raptor: LLM-Powered Semi-Structured Table Question Answering · 图 3](../assets/papers/P92_fig3.png)](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/SIGMOD26-TQA.pdf#page=9)

> **读图**　图 3　上半部分将表格布局转成树。下半部分把子问题转成操作序列，检索子表并汇总答案，右侧验证器再检查操作和结果。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3769829) · [![](../assets/icons/github.svg) 官方代码](https://github.com/weAIDB/ST-Raptor) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p94"></a>

**[DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework](https://doi.org/10.1145/3802035)**

SIGMOD 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p94) · Paper

DeepEye-SQL 先根据问题筛选表、连接路径和取值，再用不同策略生成多条 SQL。系统逐项检查语法、逻辑和结果质量，将错误反馈给生成器修订。最后按执行结果分组，低置信度时再比较候选之间的分歧。作者在 BIRD 和 Spider 上分析了各模块的作用及仍未解决的错误。

[![DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework · 图 3](../assets/papers/P94_fig3.png)](https://arxiv.org/pdf/2510.17586#page=5)

> **读图**　图 3　四个区域依次展示语义匹配、多路生成、工具检查和选择。检查失败的查询进入修订循环，执行结果的分组影响最终裁决。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3802035) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DeepEye-SQL) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p106"></a>

**[Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL](https://aclanthology.org/2026.findings-acl.253/)**

Findings of ACL 2026 · Paper

Memo-SQL 将问题分别按实体、嵌套层次和关系操作拆解，逐步执行子查询并检查结果。合成完整 SQL 后，系统用问题和查询骨架检索过去的错误、正确写法及修复建议，据此修改候选，再按不同解法的一致性选择结果。整个过程无需微调模型。

[![Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL · 图 2](../assets/papers/P106_fig2.png)](https://aclanthology.org/2026.findings-acl.253.pdf#page=3)

> **读图**　图 2　左侧展示三种分解路径，中间通过执行反馈修订子查询，右侧先组合完整查询，再用历史修复案例逐条校正。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-acl.253/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p110"></a>

**[DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aad9770292214981177c694368fae6e2-Abstract-Conference.html)**

ICLR 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p110) · Paper

DAComp 将企业数据工作拆成四类独立任务。智能体根据需求编写设计说明，按规格建立或修改相互依赖的 SQL 文件，或从业务数据出发撰写分析报告。实现与变更任务在 DuckDB 中运行并对照参考结果，设计与分析任务按分层评分细则评阅。

[![DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle · 图 1](../assets/papers/P110_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/aad9770292214981177c694368fae6e2-Paper-Conference.pdf#page=2)

> **读图**　图 1　以识别长期停滞的销售机会为例，图中依次给出设计文档、SQL 依赖图、需求变更和分析报告四种交付物。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aad9770292214981177c694368fae6e2-Abstract-Conference.html) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md)

---

<a id="p111"></a>

**[SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification](https://proceedings.iclr.cc/paper_files/paper/2026/hash/70e692da44c19710386648694e2b899b-Abstract-Conference.html)**

ICLR 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p111) · Paper

两条 SQL 在同一份数据上返回相同结果，换一份数据就可能出现差异。SpotIt 逐步扩大数据库规模上限，用约束求解寻找使两条查询产生不同结果的实例，再实际运行查询排除虚假反例。若未找到反例，验证结论只适用于给定边界和支持的 SQL 语义。

[![SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification · 图 3](../assets/papers/P111_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/70e692da44c19710386648694e2b899b-Paper-Conference.pdf#page=6)

> **读图**　图 3　预测查询与参考查询进入有界验证器。找到候选反例后重新执行两条查询，只有结果确实不同才判为有效反例。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/70e692da44c19710386648694e2b899b-Abstract-Conference.html) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p114"></a>

**[LEAF-SQL: Level-Wise Exploration with Adaptive Fine-Graining for Text-to-SQL Skeleton Prediction](https://doi.org/10.1109/ICDE65706.2026.00181)**

ICDE 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p114) · Paper

同一个问题可能通过分组连接或嵌套查询回答，过早确定查询结构会排除其他解法。LEAF-SQL 从顶层子句开始，逐步补充嵌套结构、占位符和连接条件。若某个分支的细化方案全部未通过评估，系统保留上一级骨架，最后根据候选 SQL 的执行结果投票。

[![LEAF-SQL: Level-Wise Exploration with Adaptive Fine-Graining for Text-to-SQL Skeleton Prediction · 图 4](../assets/papers/P114_fig4.png)](https://arxiv.org/pdf/2605.09295#page=4)

> **读图**　图 4　数据库结构与问题进入分层搜索，多个骨架分别生成完整查询，最后按相同执行结果分组选出 SQL。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65706.2026.00181) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Atlamtiz/LEAF-SQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p116"></a>

**[ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement](https://doi.org/10.1145/3770855.3818164)**

KDD 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p116) · Paper

直接让模型重写 SQL 有时会把正确查询改错。ErrorLLM 将问题和表列关系建图，把查询解析为语法树，用合成错误训练检测器，再结合静态检查定位错误节点。系统提取相关子树、表列和示例，按优先级修复，未检出错误时保留原查询。

[![ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement · 图 2](../assets/papers/P116_fig2.png)](https://arxiv.org/pdf/2603.03742#page=4)

> **读图**　图 2　左侧用合成样例训练错误标记。右侧示例将 2010 年新加坡大奖赛拆为年份和赛事名称两个条件，并补入按名次排序的子句。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818164) · [![](../assets/icons/github.svg) 官方代码](https://github.com/DEEP-PolyU/ErrorLLM) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p120"></a>

**[KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html)**

ICLR 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p120) · Paper

KramaBench 从六个领域的 24 个数据源收集约 1,700 份文件，设计了 104 道需要跨文件查找、清洗、整合和分析的题目。研究者为每题独立复现解法，从参考流程中提取必要操作，再把这些操作改写成可单独作答的子题。评测分别检查最终答案、生成流程对必要操作的覆盖率，以及给定子题时的实现能力，并对比自行找文件与直接提供相关文件两种条件。

[![KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes · 图 3](../assets/papers/P120_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7132f7446c0d61726c523a1af7a6a74-Paper-Conference.pdf#page=5)

> **读图**　图 3　完整任务的答案与参考答案比对，生成流程按必要操作的覆盖率评价。将这些操作拆成独立子题再测，可以检查系统能否实现指定步骤。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/Kramabench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p122"></a>

**[DeepAnalyze: Agentic Large Language Models for Autonomous Data Science](https://proceedings.mlr.press/v306/zhang26aq.html)**

ICML 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p122) · Paper

DeepAnalyze 研究如何让模型从原始文件出发，自行安排数据探索、建模和报告撰写。作者先用合成推理轨迹分别训练结构化数据理解、推理和编程，再用多轮环境交互轨迹和强化学习训练这些能力的组合。模型生成 Python 代码后，环境把执行结果传回，模型据此选择下一步操作，直至给出答案或分析报告。

[![DeepAnalyze: Agentic Large Language Models for Autonomous Data Science · 图 2](../assets/papers/P122_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26aq/zhang26aq.pdf#page=3)

> **读图**　图 2　左侧展示两类合成轨迹如何分别支持单项能力微调和多能力强化训练。右侧以读取 CSV 为例，模型执行代码查看样本行，再根据字段和返回值决定后续分析。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/zhang26aq.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/DeepAnalyze) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

配套实现 [DeepAnalyze](projects.md#o22)

---

<a id="p123"></a>

**[Scaling Generalist Data-Analytic Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/193cfa5ed44972ebcdac6d8516535b9c-Abstract-Conference.html)**

ICLR 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p123) · Paper

DataMind 从电子表格和数据库中提取字段与样本行，把前一项任务的输出用作下一项的输入，生成多步分析问题。模型为每道题生成多条调用 Python 或 SQL 的分析轨迹，依据答案一致性和执行格式筛选训练样本。训练初期侧重模仿示范，随后逐渐提高强化学习的权重，让智能体根据代码运行结果探索其他解法。

[![Scaling Generalist Data-Analytic Agents · 图 2](../assets/papers/P123_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/193cfa5ed44972ebcdac6d8516535b9c-Paper-Conference.pdf#page=3)

> **读图**　图 2　上半部分把表格转为多步问题，并筛选带有执行反馈的示范轨迹。下半部分展示智能体如何与解释器交互，同时接受专家示范和奖励信号的指导。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/193cfa5ed44972ebcdac6d8516535b9c-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/zjunlp/DataMind) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p124"></a>

**[EvoDS: Self-Evolving Autonomous Data Science Agent with Skill Learning and Context Management](https://doi.org/10.1145/3770855.3818002)**

KDD 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p124) · Paper

数据科学任务反复涉及清洗、特征构造和建模，长时间运行还会积累大量日志。EvoDS 让专门的智能体在缺少工具时生成代码，执行并验证输出，先缓存有效技能，再将反复合成的同名技能加入常用工具。各智能体按任务目标汇报结果或失败原因，调度智能体通过强化学习决定何时压缩历史、如何安排下一步。

[![EvoDS: Self-Evolving Autonomous Data Science Agent with Skill Learning and Context Management · 图 1](../assets/papers/P124_fig1.png)](https://arxiv.org/pdf/2606.03841#page=4)

> **读图**　图 1　左侧展示任务分派与执行循环，中间展示技能验证、缓存与两级上下文压缩。右侧展示如何用监督微调和强化学习联合训练调度与执行角色。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818002) · [![](../assets/icons/github.svg) 官方代码](https://github.com/usail-hkust/EvoDS) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p125"></a>

**[CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks?](https://proceedings.mlr.press/v306/zhang26ar.html)**

ICML 2026 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p125) · Paper

CoDA-Bench 根据 Kaggle 数据集在分析笔记中共同出现的频率，把主题相近的文件放进同一目录环境。研究者从可复现的计算结果反推问题，记录所需文件和参考答案，经模型试答和人工复核后保留 1,009 道题。智能体只收到分析目标，需要在 Linux 沙箱中探索目录并编程作答，评测分别核对所用文件集合和最终答案。

[![CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks? · 图 1](../assets/papers/P125_fig1.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26ar/zhang26ar.pdf#page=1)

> **读图**　图 1　上方对比代码任务与数据分析任务。下方示例要求先在混杂文件中找到相关表，再将 GDP 数值与国家名整合后计算答案。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/zhang26ar.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/CoDA-Bench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p132"></a>

**[Benchmarking Text-to-SQL under Role-Based Access Control](https://doi.org/10.1145/3837098)**

PACMMOD 2026 · SIGMOD 2027 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p132) · Paper

同一个问题交给不同岗位的用户，有人可以查询，有人应被拒绝。研究者依据数据库结构生成角色和权限，经人工复核后，将每道题与各角色配对，解析参考 SQL 涉及的表、列和操作来确定授权状态。评测分别检查查询结果、权限违规和误拒，并比较向模型展示全部库结构与仅展示授权部分的差异。

[![Benchmarking Text-to-SQL under Role-Based Access Control · 图 1](../assets/papers/P132_fig1.png)](https://arxiv.org/pdf/2607.22115#page=3)

> **读图**　图 1　左侧从数据库结构生成角色和策略，并依据参考 SQL 为角色与问题的组合标注授权状态。右侧收集模型的查询或拒绝响应，分开统计执行正确性与权限合规性。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3837098) · [![](../assets/icons/github.svg) 官方代码](https://github.com/2020dfff/RBAC-Text2SQL-Benchmark) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="group-p13"></a>

## 2025

<a id="p13"></a>

**[Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html)**

ICLR 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p13) · Paper

Spider 2.0 让模型在真实项目环境中完成企业数据库任务。模型需要查阅库表元数据、SQL 方言文档和项目代码，执行一条或多条查询，并根据运行结果修改代码。作者用 632 个任务评测了这一过程。

[![Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows · 图 1](../assets/papers/P13_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/46c10f6c8ea5aa6f267bcdabcb123f97-Paper-Conference.pdf#page=2)

> **读图**　图 1 把方言文档和项目代码放在查询环境里。模型可在执行过程中继续查阅这些材料，修正下一条语句。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

提出评测 [Spider 2.0](benchmarks.md#b06)

---

<a id="p16"></a>

**[LinkAlign: Scalable Schema Linking for Real-World Large-Scale Multi-Database Text-to-SQL](https://aclanthology.org/2025.emnlp-main.51/)**

EMNLP 2025 · Paper

多个数据库里常有名称相近的表和字段。LinkAlign 根据用户问题反复检索候选库，利用检索结果改写问题并补查，过滤无关库，再从目标库中选出表和字段，供下游模型生成 SQL。各步骤既可按固定流程执行，也可由多个智能体协作完成。

[![LinkAlign: Scalable Schema Linking for Real-World Large-Scale Multi-Database Text-to-SQL · 图 1](../assets/papers/P16_fig1.png)](https://aclanthology.org/2025.emnlp-main.51.pdf#page=4)

> **读图**　图 1 左下方标出了交接点。LinkAlign 交给下游模型的是选中的库、表和字段，后续模型据此编写 SQL。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.emnlp-main.51/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Satissss/LinkAlign) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

配套实现 [LinkAlign](projects.md#o15)

---

<a id="p17"></a>

**[DCG-SQL: Enhancing In-Context Learning for Text-to-SQL with Deep Contextual Schema Link Graph](https://aclanthology.org/2025.acl-long.748/)**

ACL 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p17) · Paper

DCG-SQL 用当前问题和数据库的表列关系来挑选提示示例。模型先筛选相关表列，再把问题词与表列之间的联系表示为图。图编码器从样例库检索结构相近的示例，语言模型结合示例、用户问题和目标库结构生成 SQL。

[![DCG-SQL: Enhancing In-Context Learning for Text-to-SQL with Deep Contextual Schema Link Graph · 图 1](../assets/papers/P17_fig1.png)](https://aclanthology.org/2025.acl-long.748.pdf#page=3)

> **读图**　图 1 先删去无关表列，再把词语与保留字段之间的联系编码成图。检索器用这张图找示例，生成器据此写查询。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.748/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/jjklle/DCG-SQL) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p21"></a>

**[ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases](https://aclanthology.org/2025.acl-demo.27/)**

ACL System Demonstrations 2025 · Paper

ADEPT-SQL 面向企业数据库中的专业术语、复杂表结构和模型计算成本问题。系统依次进行领域术语扩展、相关表列匹配和历史查询检索，再将表结构提示、术语消歧和相似 SQL 示例组合起来，引导较小的开源模型生成查询。作者在石油工程领域的真实数据库上评测执行准确率。

[![ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases · 图 1](../assets/papers/P21_fig1.png)](https://aclanthology.org/2025.acl-demo.27.pdf#page=2)

> **读图**　图 1 中，示例检索是否命中决定后续提示的内容。命中时带入历史问答，未命中时采用有针对性的零样本提示。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-demo.27/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p22"></a>

**[Text-to-SQL for Enterprise Data Analytics](https://arxiv.org/abs/2507.14372)**

AAE Workshop @ KDD 2025 · Paper

LinkedIn 将库表元数据、历史查询、内部文档和代码组织成知识图谱，并通过聚类为不同团队和业务域确定相关数据表。查询智能体从图谱检索并排序上下文，生成 SQL，自动修正不存在的引用和语法错误；对话界面同时支持数据发现、查询编写和调试。作者通过内部评测及消融实验分析各组件的贡献。

[![Text-to-SQL for Enterprise Data Analytics · 图 2](../assets/papers/P22_fig2.png)](https://arxiv.org/pdf/2507.14372#page=3)

> **读图**　图 2 中的修复路径取决于错误类型。发现不存在的表或列时，研究智能体会重新查询图谱，补充有效的结构信息。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2507.14372) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p25"></a>

**[Alpha-SQL: Zero-Shot Text-to-SQL using Monte Carlo Tree Search](https://proceedings.mlr.press/v267/li25dt.html)**

ICML 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p25) · Paper

Alpha-SQL 用蒙特卡洛树搜索构造 SQL。语言模型在每个中间状态提出选表、定位字段值、生成或修订查询等动作，形成多条候选路径。系统比较候选 SQL 的执行结果，用结果一致性为搜索提供反馈，并从候选中选出最终查询。

[![Alpha-SQL: Zero-Shot Text-to-SQL using Monte Carlo Tree Search · 图 3](../assets/papers/P25_fig3.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/li25dt/li25dt.pdf#page=4)

> **读图**　图 3 左侧的模型提出下一步动作，中部搜索树扩展候选路径，右侧才根据执行结果的一致性选出查询。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/li25dt.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/Alpha-SQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p26"></a>

**[Structure-Guided Large Language Models for Text-to-SQL Generation](https://proceedings.mlr.press/v267/zhang25k.html)**

ICML 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p26) · Paper

SGU-SQL 分别将用户问题的句法与语义依赖、数据库的表列关系表示为图，再对齐问题中的概念与库表。系统按 SQL 语法把复杂查询拆成子任务，将相关结构和子任务写入提示，指导语言模型生成完整查询。

[![Structure-Guided Large Language Models for Text-to-SQL Generation · 图 1](../assets/papers/P26_fig1.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhang25k/zhang25k.pdf#page=3)

> **读图**　图 1 左侧的两张图分别描述问题和库表。对齐后的节点关系进入右侧的子任务提示，用来确定每步涉及的字段。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/zhang25k.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p36"></a>

**[Reliable Text-to-SQL with Adaptive Abstention](https://doi.org/10.1145/3709719)**

PACMMOD (SIGMOD) 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p36) · Paper

当同一个词可能指向不同表或列时，RTS 在选择表和列的过程中识别容易出错的位置。它用共形预测校准语言模型各隐藏层的分类器，汇总预测后定位有疑问的表或列。系统可以暂停作答，也可以请用户确认候选项，再将选中的表和列交给 SQL 生成模型。

[![Reliable Text-to-SQL with Adaptive Abstention · 图 2](../assets/papers/P36_fig2.png)](https://arxiv.org/pdf/2501.10858#page=2)

> **读图**　图 2 中的 race 有多种解释。三个分支分别展示暂停作答、请用户核实表名，以及让用户从候选项中给出线索。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709719) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p38"></a>

**[OmniSQL: Synthesizing High-quality Text-to-SQL Data at Scale](https://doi.org/10.14778/3749646.3749723)**

PVLDB 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p38) · Paper

为了让模型学会处理不同领域和难度的查询，作者从网页表格推演业务场景，构造带主外键的关系数据库，再按复杂度生成 SQL。系统为每条 SQL 生成不同风格的提问，筛选语义一致的表述，并按执行结果投票选出推理过程。作者将这些样本整理成 SynSQL-2.5M，并与 Spider 和 BIRD 样本一起微调出 OmniSQL 系列模型。

[![OmniSQL: Synthesizing High-quality Text-to-SQL Data at Scale · 图 1](../assets/papers/P38_fig1.png)](https://arxiv.org/pdf/2503.02240#page=4)

> **读图**　图 1 从数据表逐步构造 SQL、问题和推理说明。每一步各有筛选条件，前一步留下的样本决定下一步的输入。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3749646.3749723) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/OmniSQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p40"></a>

**[STaR-SQL: Self-Taught Reasoner for Text-to-SQL](https://aclanthology.org/2025.acl-long.1187/)**

ACL 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p40) · Paper

为让模型学会把复杂问题拆成查询步骤，STaR-SQL 让模型自行生成推理说明和 SQL，用答案正确的样本微调生成器。对初次生成失败的样本，训练时以参考 SQL 为提示重新生成说明，减少简单问题在训练集中的占比。系统还用正误样本训练验证器，推理时从多个候选中选出得分最高的 SQL。

[![STaR-SQL: Self-Taught Reasoner for Text-to-SQL · 图 2](../assets/papers/P40_fig2.png)](https://aclanthology.org/2025.acl-long.1187.pdf#page=4)

> **读图**　图 2 中，初次失败的样本有两种用途。参考 SQL 可帮助重新生成推理过程，失败记录也可作为验证器的反例。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.1187/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p43"></a>

**[DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing](https://doi.org/10.14778/3746405.3746426)**

PVLDB 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p43) · Paper

从长合同中一次提取多类条款容易遗漏内容。DocETL 接收用户用 YAML 描述的处理流程，智能体可按条款类型拆分抽取任务，或将长文分块、补入邻近上下文再汇总。系统为任务生成检查标准，在样本文档上比较候选方案，选出用于处理整批文档的流程。

[![DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing · 图 1](../assets/papers/P43_fig1.png)](https://arxiv.org/pdf/2410.12189#page=2)

> **读图**　图 1 以按人汇总违规记录为例。优化器可以拆开抽取任务，也可以分块处理文档，随后继续评估新生成的操作。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3746405.3746426) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ucbepic/docetl) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

配套实现 [DocETL](projects.md#o13)

---

<a id="p44"></a>

**[AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf)**

PVLDB 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p44) · Paper

用户问哪个国家二月获得的奖牌最多，表里却只在选手姓名旁标出国家代码，日期和奖牌数也可能格式不一。AutoPrep 先把问题写成类似 SQL 的分析草稿，逐个子句确定要派生、规范化或保留哪些列。不同智能体分工编写和执行 Python 代码，依据报错修正程序，再把处理后的表交给问答模型。

[![AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework · 图 4](../assets/papers/P44_fig4.png)](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf#page=6)

> **读图**　图 4 的奖牌统计需要按国家和月份分组。流程先从姓名旁提取国家代码，并统一日期和计数格式，再把表交给分析器。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/AutoPrep) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p45"></a>

**[Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf)**

PVLDB 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p45) · Paper

LOTUS 将筛选、连接、排序和聚合等数据库操作扩展为可接受自然语言条件的语义算子。每个算子以高质量参考算法定义预期行为，优化器在满足统计准确性要求的前提下选择成本更低的实现。作者展示了多种算子的加速方法；其准确性保证针对单个算子与参考算法的一致程度，而非整条查询的最终正确性。

[![Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS · 图 1](../assets/papers/P45_fig1.png)](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf#page=2)

> **读图**　图 1 先检索相关论文，再按摘要中的基线比较筛选，最后汇总入选摘要。筛选条件决定哪些论文会进入最终综述。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/lotus-data/lotus) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p47"></a>

**[A Survey on Employing Large Language Models for Text-to-SQL Tasks](https://doi.org/10.1145/3737873)**

ACM Computing Surveys 2025 · Paper

这篇综述沿提示工程和微调两条路线梳理大语言模型如何把问题转成 SQL。前者按输入准备、推理生成和结果处理拆解，后者按训练目标、训练方法、数据来源和模型评估组织。作者对照 Spider 1.0、BIRD 和 Spider 2.0 榜单，讨论表与列的匹配、候选纠错和执行反馈在不同任务中的作用。

[![A Survey on Employing Large Language Models for Text-to-SQL Tasks · 图 1](../assets/papers/P47_fig1.png)](https://arxiv.org/pdf/2407.15186#page=3)

> **读图**　图 1 左侧关注推理时怎样组合问题、库表和示例，右侧关注怎样准备训练数据并评估微调后的模型。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3737873) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p51"></a>

**[DataLab: A Unified Platform for LLM-Powered Business Intelligence](https://doi.org/10.1109/ICDE65448.2025.00326)**

ICDE 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p51) · Paper

DataLab 把数据准备、查询、分析和制图放在同一本可编辑的计算笔记本中。平台从历史脚本和数据血缘中提取业务知识，结合企业术语构建知识图谱，供各任务智能体查阅。智能体通过共享缓冲区交换中间结果，按单元格依赖选择上下文，用户可以修改生成的 SQL、Python 代码或图表后继续分析。

[![DataLab: A Unified Platform for LLM-Powered Business Intelligence · 图 1](../assets/papers/P51_fig1.png)](https://arxiv.org/pdf/2412.02205#page=3)

> **读图**　图 1 上层展示不同智能体操作的笔记本，下层说明领域知识、通信和单元格依赖怎样决定它们能读取哪些上下文。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65448.2025.00326) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p54"></a>

**[ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration](https://arxiv.org/abs/2502.00675)**

arXiv 2025 · Paper

面对包含大量相似表和嵌套字段的数据库，ReFoRCE 先合并相似表的结构说明，必要时再筛选相关表。模型并行生成多条 SQL，依据执行反馈修正后对结果投票。若最高票并列，智能体才额外查询字段的类型和取值，再生成候选并投票决定答案。

[![ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration · 图 1](../assets/papers/P54_fig1.png)](https://arxiv.org/pdf/2502.00675#page=2)

> **读图**　图 1 的港口例子中，首轮投票未能选出答案。系统随后检查列值，修正候选并重新投票，额外探查由平票触发。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2502.00675) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Snowflake-Labs/ReFoRCE) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p56"></a>

**[MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL](https://aclanthology.org/2025.coling-main.36/)**

COLING 2025 · Paper

复杂问题涉及多步计算，过长的数据库模式还会把无关列带入 SQL。MAC-SQL 在模式过长时先筛选相关表和字段，再把问题拆成子问题，逐步合成查询。修正智能体调用 SQLite 检查查询并根据反馈改写错误 SQL。作者还用三个角色的指令样本微调 Code Llama，得到 SQL-Llama。

[![MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL · 图 2](../assets/papers/P56_fig2.png)](https://aclanthology.org/2025.coling-main.36.pdf#page=2)

> **读图**　图 2 中，Selector 控制输入规模，Decomposer 组合子查询，Refiner 再利用数据库反馈改写生成结果。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.coling-main.36/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/wbbeyourself/MAC-SQL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p70"></a>

**[SQLens: An End-to-End Framework for Error Detection and Correction in Text-to-SQL](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html)**

NeurIPS 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p70) · Paper

SQLens 用于排查能执行却答非所问的 SQL。它从查询计划、数据库元数据和模型对问题的理解中收集可疑子句，用弱监督汇总这些信号并估计查询是否正确。模型每轮优先修复一个关键问题，重新检测后再继续，最后比较原查询与修订版，选出更符合提问的版本。

[![SQLens: An End-to-End Framework for Error Detection and Correction in Text-to-SQL · 图 1](../assets/papers/P70_fig1.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/c57812dee8acade8c5e385260b2cde28-Paper-Conference.pdf#page=2)

> **读图**　图 1 中，修复器每次处理选择器指出的一项问题，再把新查询送回检测器。最后的审核器决定采用原稿还是修订稿。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p71"></a>

**[SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html)**

NeurIPS 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p71) · Paper

用户报告 SQL 问题时，模型需要根据故障描述和原查询判断哪里出错，并保留用户原意。BIRD-CRITIC 在新数据库环境中重现真实问题，要求修订后的 SQL 通过该任务的全部测试。作者还构建 SIX-GYM，从正确查询反推故障，借助修复计划生成交互轨迹并微调出 BIRD-FIXER。

[![SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications · 图 2](../assets/papers/P71_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bfbf4ec87e1e331f0b1adc483b53b6b-Paper-Conference.pdf#page=3)

> **读图**　图 2 将用户报告里的故障移入新的数据库环境。问题、错误查询、参考修复和测试随环境一起重写，以便复现并验证同一类错误。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

提出评测 [BIRD-CRITIC](benchmarks.md#b22)

---

<a id="p72"></a>

**[PARROT: A Benchmark for Evaluating LLMs in Cross-System SQL Translation](https://arxiv.org/abs/2509.23338)**

arXiv 2025 · Paper

PARROT 评测模型将已有 SQL 迁移到另一数据库方言后，查询能否执行并保持结果一致。作者从公开基准和企业迁移任务中筛选查询，结合规则工具、模型和人工修订生成参考译文，再用方言解析器与测试数据核对。基准分别报告目标系统可执行率和结果一致率。

[![PARROT: A Benchmark for Evaluating LLMs in Cross-System SQL Translation · 图 2](../assets/papers/P72_fig2.png)](https://arxiv.org/pdf/2509.23338#page=4)

> **读图**　图 2 从公开查询和企业任务出发，经脱敏和标注得到方言对。语法核查与结果核查分别处理能否运行和含义是否一致。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2509.23338) · [![](../assets/icons/github.svg) 官方代码](https://github.com/OpenDataBox/PARROT) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [PARROT](benchmarks.md#b23)

---

<a id="p88"></a>

**[CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL](https://proceedings.iclr.cc/paper_files/paper/2025/hash/974ff7b5bf08dbf9400b5d599a39c77f-Abstract-Conference.html)**

ICLR 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p88) · Paper

CHASE-SQL 先从数据库检索与问题相关的取值，再分别按子问题分解、查询执行计划和按题合成的示例生成候选 SQL。修复模块根据执行反馈改写候选，训练过的选择模型逐对判断哪条更符合问题，再汇总比较结果。作者在 BIRD 开发集上对照了这种选择方式与按执行结果投票的差异。

[![CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL · 图 1](../assets/papers/P88_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/974ff7b5bf08dbf9400b5d599a39c77f-Paper-Conference.pdf#page=3)

> **读图**　图 1　三条生成路径共用检索到的取值。修复模块处理候选的执行问题，选择器比较修订后的 SQL，给出最终查询。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/974ff7b5bf08dbf9400b5d599a39c77f-Abstract-Conference.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p91"></a>

**[Are Large Language Models Ready for Multi-Turn Tabular Data Analysis?](https://proceedings.mlr.press/v267/li25aj.html)**

ICML 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p91) · Paper

CoTA 用多智能体模拟业务人员和分析人员围绕表格展开的连续对话，再标注每轮应完成的操作与答案。评测区分常规分析、执行操作、使用私有库及两者结合的场景，分别检查代码题和选择题。作者比较了直接作答、调用工具和利用对话反思的分析方式，考察模型如何将先前信息用于后续问题。

[![Are Large Language Models Ready for Multi-Turn Tabular Data Analysis? · 图 2](../assets/papers/P91_fig2.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/li25aj/li25aj.pdf#page=4)

> **读图**　图 2　从表格资源出发，模拟环境为不同角色设置目标和场景，记录多轮交互，再从日志中整理出可评分的问题与答案。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/li25aj.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/tapilot-crossing/tapilot_code) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p95"></a>

**[You Only Read Once (YORO): Learning to Internalize Database Knowledge for Text-to-SQL](https://aclanthology.org/2025.naacl-long.94/)**

NAACL 2025 · Paper

YORO 把理解目标数据库的工作移到训练阶段。它根据表结构和实际取值合成问句与 SQL，训练面向特定数据库的模型。推理时只提供数据库标识和问题，模型从参数中调用学到的表列知识。作者在 Spider、KaggleDBQA 和 BIRD 上比较了这种做法与每次输入表结构的差异。

[![You Only Read Once (YORO): Learning to Internalize Database Knowledge for Text-to-SQL · 图 2](../assets/papers/P95_fig2.png)](https://aclanthology.org/2025.naacl-long.94.pdf#page=3)

> **读图**　图 2　左侧用合成数据训练数据库专家，回答时只需传入库标识与问题。右侧对照流程在每次提问时都检索取值并序列化表结构。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.naacl-long.94/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p97"></a>

**[SQL-R1: Training Natural Language to SQL Reasoning Model By Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf)**

NeurIPS 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p97) · Paper

多表连接和嵌套查询往往有多种写法。SQL-R1 为同一问题采样多条推理路径，把输出格式、能否执行、结果是否正确和推理长度合成奖励，用组内相对得分更新模型。作者比较了冷启动和合成数据的影响，并在 Spider、BIRD 及改写问题上测试生成的 SQL。

[![SQL-R1: Training Natural Language to SQL Reasoning Model By Reinforcement Learning · 图 1](../assets/papers/P97_fig1.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf#page=2)

> **读图**　图 1　上方展示监督微调如何学习示例，另一条路径把候选查询送入数据库，执行反馈参与下一轮训练。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/IDEA-FinAI/SQL-R1) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p100"></a>

**[Palimpzest: Optimizing AI-Powered Analytics with Declarative Query Processing](https://www.vldb.org/cidrdb/papers/2025/p12-liu.pdf)**

CIDR 2025 · Paper

Palimpzest 让开发者声明要从文本和图像中提取哪些字段、按什么条件过滤。系统把查询编译为逻辑计划，再为各个算子尝试不同模型、提示或生成的代码。它在样本上试跑候选方案，根据实测费用、耗时和质量估计选择执行计划。论文用房源检索展示不同约束下的选择。

[![Palimpzest: Optimizing AI-Powered Analytics with Declarative Query Processing · 图 1](../assets/papers/P100_fig1.png)](https://www.vldb.org/cidrdb/papers/2025/p12-liu.pdf#page=2)

> **读图**　图 1　声明式程序经过编译和计划生成后，系统抽样运行候选计划，结合用户约束选出方案并返回关系表。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/cidrdb/papers/2025/p12-liu.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/palimpzest) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p102"></a>

**[AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML](https://proceedings.mlr.press/v267/trirat25a.html)**

ICML 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p102) · Paper

AutoML-Agent 从自然语言需求中提取数据、任务和约束，检索外部资料并拟定多套方案。数据和模型智能体先模拟数据处理和模型选择，再由操作智能体生成、运行和调试代码。论文分别检验代码能否执行、模型表现如何，以及附加约束如何影响两者。

[![AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML · 图 2](../assets/papers/P102_fig2.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/trirat25a/trirat25a.pdf#page=4)

> **读图**　图 2　从需求校验、检索规划到数据处理和模型搜索，多个智能体分工形成实现方案。右侧的验证步骤会把不合要求的结果退回修订。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/trirat25a.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/deepauto-ai/automl-agent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p103"></a>

**[DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?](https://proceedings.iclr.cc/paper_files/paper/2025/hash/50e9ad960ae78b741a6b4fea533f2eaf-Abstract-Conference.html)**

ICLR 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p103) · Paper

DSBench 收录 466 道数据分析题和 74 项数据建模任务。分析题要求结合题面、图片和电子表格找到答案，建模任务要求从竞赛文件训练模型并提交预测。作者分别按答案正确率和相对于基线及竞赛最佳成绩的表现评价两类任务，保留了跨文件推理和长上下文要求。

[![DSBench: How Far Are Data Science Agents from Becoming Data Science Experts? · 图 1](../assets/papers/P103_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/50e9ad960ae78b741a6b4fea533f2eaf-Paper-Conference.pdf#page=2)

> **读图**　图 1　以选民人数统计为例，智能体要从题面表格查出选区编号，再用代码筛选另一份工作簿中的记录，将计数结果与答案比对。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/50e9ad960ae78b741a6b4fea533f2eaf-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/LiqiangJing/DSBench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p104"></a>

**[Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation](https://doi.org/10.14778/3742728.3742734)**

PVLDB 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p104) · Paper

MegaTran 处理用户只给出少量输入输出示例、转换规则不完整的场景。轻量模型先识别转换类型，补充任务说明，再由更大的模型生成代码。执行器用示例检查代码，出错时反馈修复建议，必要时检索相关库的文档。论文比较了不同数据转换任务的正确率和模型调用成本。

[![Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation · 图 4](../assets/papers/P104_fig4.png)](https://www.vldb.org/pvldb/vol18/p2371-tang.pdf#page=5)

> **读图**　图 4　图中展开了代码生成阶段。生成的程序先接受测试，未通过时可根据错误反馈修改代码，或把相关文档补入提示后重试。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3742728.3742734) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/megatran) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p105"></a>

**[Automatic Database Configuration Debugging using Retrieval-Augmented Language Models](https://doi.org/10.1145/3709663)**

SIGMOD 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p105) · Paper

Andromeda 面向数据库配置故障诊断。系统离线索引历史问题和数据库手册，在线根据用户描述检索相关材料，结合目标数据库的异常运行指标，推断可能需要调整的参数及取值。作者分别考察推荐参数与参考答案的重合程度，以及应用配置后实际解决问题的比例。

[![Automatic Database Configuration Debugging using Retrieval-Augmented Language Models · 图 3](../assets/papers/P105_fig3.png)](https://arxiv.org/pdf/2412.07548#page=4)

> **读图**　图 3　下半部分将历史问答和手册编码入库。上半部分汇合文档检索和运行指标分析结果，由推理模块给出配置建议。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709663) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/Andromeda) · [数据管理](topics/management.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p107"></a>

**[SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf)**

PVLDB 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p107) · Paper

用户连续问数时，常省略上一轮的筛选条件或使用含义不明确的业务术语。SiriusBI 从对话中补齐条件，检索业务知识并按需追问，再根据领域和标注数据选择直接生成 SQL 或先构造语义表示。分析模块根据查询结果拆分任务，调用统计和预测工具生成报告。

[![SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence · 图 2](../assets/papers/P107_fig2.png)](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf#page=3)

> **读图**　图 2　上方从对话补全走向意图澄清，中间的知识库为选表和查询提供业务定义。下方将 SQL 结果交给数据准备与分析工具。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TencentBigData-SiriusAI/SiriusBI) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p108"></a>

**[Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf)**

PVLDB 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p108) · Paper

面对陌生数据库，TiInsight 先从列到表再到整个库逐层归纳数据含义。系统用这些摘要识别歧义并拆解问题，筛出相关表列后生成 SQL，再根据执行计划与运行反馈修正查询。TiChart 根据结果列的类型和绘图规则选择图表。

[![Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models · 图 1](../assets/papers/P108_fig1.png)](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf#page=3)

> **读图**　图 1　左侧按列、表、库汇总数据上下文。右侧自下而上展示问题拆解、TiSQL 查询与 TiChart 可视化。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p109"></a>

**[InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html)**

ICLR 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p109) · Paper

InsightBench 按 ServiceNow 表结构合成业务数据，预先设置诸如工单处理时间逐渐变长的现象。智能体拿到一个分析目标后，自行提出问题、编写代码、绘图并解释结果。评测将逐条发现和最终摘要分别与专家笔记比较。

[![InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation · 图 2](../assets/papers/P109_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/0dfe31d6e703e138d46a7d2fced38b7c-Paper-Conference.pdf#page=4)

> **读图**　图 2　从工单表出发，研究者用斜率控制处理时长的变化，再记录每一步的问题、图表、解释以及是否发现了预设趋势。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ServiceNow/insight-bench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p115"></a>

**[Grounding Natural Language to SQL Translation with Data-Based Self-Explanations](https://ieeexplore.ieee.org/document/11113103)**

ICDE 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p115) · Paper

一条 SQL 即使能运行，也可能答非所问。CycleSQL 依次执行候选查询，追溯产生结果的原始记录，把筛选、连接和聚合条件补入自然语言解释。推断模型据此核对原问题，选择首个通过验证的候选，若均未通过则回退至原首选。

[![Grounding Natural Language to SQL Translation with Data-Based Self-Explanations · 图 3](../assets/papers/P115_fig3.png)](https://arxiv.org/pdf/2411.02948#page=3)

> **读图**　图 3　数据追踪器为结果找到来源，语义增强器补充查询操作。验证器根据解释决定接受当前 SQL 或继续检验下一条。

[![](../assets/icons/file.svg) 论文原文](https://ieeexplore.ieee.org/document/11113103) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Kaimary/CycleSQL) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p119"></a>

**[QUEST: Query Optimization in Unstructured Document Analysis](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf)**

PVLDB 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p119) · Paper

在法律文书等文本上执行查询时，同一属性在不同文档中的抽取成本可能差异很大。QUEST 先用文档摘要筛选来源，再从样本文档中找到包含目标属性的片段，用这些示例检索其他文档中的证据。执行时，系统逐篇估计抽取成本，结合条件通过率安排过滤顺序，并把连接条件转为可提前执行的过滤操作，减少无效抽取。

[![QUEST: Query Optimization in Unstructured Document Analysis · 图 1](../assets/papers/P119_fig1.png)](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf#page=4)

> **读图**　图 1　上层展示文档与片段两级索引，中层从样本文档提取属性证据以检索相关片段。下层展示如何逐篇调整过滤顺序，以及将连接转化为过滤的过程。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/qiyandeng/QUEST) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p121"></a>

**[nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow](https://aclanthology.org/2025.acl-long.960/)**

ACL 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p121) · Paper

用户想按产品统计投诉量并绘制柱状图时，产品名和投诉记录可能分属两张表。nvAgent 先筛选表列、解释连接关系，再用可视化查询语言（VQL）搭出图表和查询骨架，填入字段、连接条件与分组规则。验证智能体将 VQL 转为 Python 执行，出错时把信息交回规划智能体修改 VQL，成功后输出图表。

[![nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow · 图 2](../assets/papers/P121_fig2.png)](https://aclanthology.org/2025.acl-long.960.pdf#page=3)

> **读图**　图 2　图中按产品统计投诉量。处理智能体根据产品编号关联产品表和投诉表，规划智能体生成柱状图查询，验证智能体执行代码并将错误反馈给规划智能体。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.960/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/geliang0114/nvAgent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p129"></a>

**[ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL](https://proceedings.iclr.cc/paper_files/paper/2025/hash/212b143b5a5d6b88feb0fb1441b9756e-Abstract-Conference.html)**

ICLR 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p129) · Paper

ROUTE 研究如何让小型开源模型在生成 SQL 时减少选错表列和写错子句的情况。作者从问题与 SQL 配对中构建四类训练样本，让同一个模型学习表列匹配、查询生成、纠错与续写。推理时，模型合并直接选出的表列与初稿引用的表列，生成并检查查询，对涉及三张及以上表的查询再尝试截断续写。

[![ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL · 图 1](../assets/papers/P129_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/212b143b5a5d6b88feb0fb1441b9756e-Paper-Conference.pdf#page=3)

> **读图**　图 1　左侧将过滤和合成后的样例用于四项任务的联合微调。右侧展示从表列匹配到查询纠错的流程，涉及超过两张表的查询还进入续写分支。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/212b143b5a5d6b88feb0fb1441b9756e-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/D2I-ai/Route) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p130"></a>

**[SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL](https://aclanthology.org/2025.acl-long.552/)**

ACL 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p130) · Paper

当生成的 SQL 选错字段或遗漏筛选步骤时，仅凭最终语句很难定位哪一步出了错。SHARE 用三个小模型依次把 SQL 转为类似 pandas 的操作序列、核对表列引用，再结合问题修正操作逻辑。原生成模型根据修订后的序列重写 SQL，作者在四个跨库查询基准上评测单轮修订的效果。

[![SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL · 图 2](../assets/papers/P130_fig2.png)](https://aclanthology.org/2025.acl-long.552.pdf#page=3)

> **读图**　图 2　左侧展示如何通过回译、掩码与错误扰动构造训练样本。右侧展示三个小模型如何依次展开操作、修正表列与调整逻辑，再把修订后的操作序列反馈给 SQL 生成模型。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.552/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/quge2023/SHARE) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p131"></a>

**[Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning](https://aclanthology.org/2025.acl-long.853/)**

ACL 2025 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p131) · Paper

表格问答中，选错一行就可能让后续计算出错。Table-Critic 先由判断智能体逐步检查推理过程，批评智能体按错误类型检索模板并定位首个错误。修订智能体从该步重新推导答案，检查通过后，整理智能体从修改记录中提炼模板供后续问题使用。

[![Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning · 图 1](../assets/papers/P131_fig1.png)](https://aclanthology.org/2025.acl-long.853.pdf#page=2)

> **读图**　图 1　示例中，模型起初选错了球员所在的行。检查和批评智能体定位选行错误，修订智能体重新选择第 2 行并更新答案，下方展示模板树如何增添模板和分支。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.853/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Peiying-Yu/Table-Critic) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p133"></a>

**[Next-Generation Database Interfaces: A Survey of LLM-Based Text-to-SQL](https://doi.org/10.1109/TKDE.2025.3609486)**

TKDE 2025 · Paper

这篇综述从问题歧义、表列关系、复杂 SQL 和跨领域迁移四个难点出发，梳理大模型如何把自然语言问题转换为数据库查询。作者将上下文学习拆成任务分解、提示优化、推理增强和执行反馈四类做法，再与预训练、数据增强和多任务微调等训练方法对照。论文还区分了比较 SQL 结构、核对执行结果和衡量执行效率的指标，说明不同基准各自检验哪些能力。

[![Next-Generation Database Interfaces: A Survey of LLM-Based Text-to-SQL · 图 3](../assets/papers/P133_fig3.png)](https://arxiv.org/pdf/2406.08426#page=3)

> **读图**　图 3　分类树上方按数据集特征和评价方式整理基准，下方按上下文学习与微调拆分技术路线。每个分支列出代表工作，可沿同一方法的多个分支查看它组合了哪些技术。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/TKDE.2025.3609486) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="group-p10"></a>

## 2024

<a id="p10"></a>

**[Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation](https://doi.org/10.14778/3641204.3641221)**

PVLDB 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p10) · Paper

作者在相同数据集上比较了表结构怎样写进提示、怎样挑选示例，以及示例长度与执行准确率的关系。基于这些实验，DAIL-SQL 用建表语句描述目标数据库，结合问题相似度和预测 SQL 的结构挑选示例。示例只保留问题和 SQL，以减少提示长度。

[![Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation · 图 7](../assets/papers/P10_fig7.png)](https://arxiv.org/pdf/2308.15363#page=12)

> **读图**　图 7 的横轴是平均提示长度，纵轴是执行准确率。同一面板内，越靠左上方的配置用越短的提示取得越高的准确率。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3641204.3641221) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p11"></a>

**[InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks](https://proceedings.mlr.press/v235/hu24s.html)**

ICML 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p11) · Paper

InfiAgent-DABench 评测智能体能否根据用户问题分析 CSV 文件并给出正确结果。作者构建了带参考答案和输出格式要求的分析题，让智能体规划步骤、编写并执行 Python，再核对最终答案。论文还比较了不同模型，并用同一框架评测专门训练的数据分析智能体。

[![InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks · 图 1](../assets/papers/P11_fig1.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hu24s/hu24s.pdf#page=2)

> **读图**　图 1 的沙箱执行代码并把输出交还智能体。评分环节检查智能体据此提交的答案，代码成功运行只完成了中间一步。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v235/hu24s.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/InfiAgent/InfiAgent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [InfiAgent-DABench](benchmarks.md#b05)

---

<a id="p12"></a>

**[Text2SQL is Not Enough: Unifying AI and Databases with TAG](https://arxiv.org/abs/2408.14717)**

arXiv 2024 · Paper

TAG 研究同时需要数据库计算和语言理解的问题，例如汇总票房最高的经典爱情片的影评。系统先把请求转成查询，再结合数据库操作与语言模型找到相关记录，最后根据记录生成回答。论文用人工编写的查询流程验证了这一思路，并分别评估可精确判分和需要定性判断的问题。

[![Text2SQL is Not Enough: Unifying AI and Databases with TAG · 图 1](../assets/papers/P12_fig1.png)](https://arxiv.org/pdf/2408.14717#page=2)

> **读图**　图 1 的电影案例把任务拆成选片和读评论。票房字段可以排序，判断影片是否经典、概括评论还需要语言模型。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2408.14717) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TAG-Research/TAG-Bench) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p46"></a>

**[ReAcTable: Enhancing ReAct for Table Question Answering](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf)**

PVLDB 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p46) · Paper

表格中的一列可能同时包含姓名和国家缩写，回答按国家统计的问题需要先拆出信息。ReAcTable 让模型每轮选择执行 SQL、运行 Python 或直接回答。执行器把变换后的中间表交回模型，供下一轮继续筛选和聚合，系统还可对多次尝试的答案进行投票。

[![ReAcTable: Enhancing ReAct for Table Question Answering · 图 1](../assets/papers/P46_fig1.png)](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf#page=2)

> **读图**　图 1 先用 SQL 选出前十名车手，接着用 Python 拆出国家缩写，最后交回 SQL 按国家计数。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/yunjiazhang/ReAcTable) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p55"></a>

**[CHESS: Contextual Harnessing for Efficient SQL Synthesis](https://arxiv.org/abs/2405.16755)**

arXiv 2024 · Paper

CHESS 从问题中提取关键词，在数据库中查找对应取值，并从目录中检索字段解释。面对大型数据库，它先筛列、选表，再确定生成 SQL 所需的字段。候选查询若报错或返回空集，模型会依据执行反馈修订。在算力充足的配置中，模型还会针对候选间的语义差异编写自然语言测试，选出通过测试最多的查询。

[![CHESS: Contextual Harnessing for Efficient SQL Synthesis · 图 2](../assets/papers/P55_fig2.png)](https://arxiv.org/pdf/2405.16755#page=5)

> **读图**　图 2 围绕最快圈速查询展开。前段用取值和字段说明缩小范围，后段用自然语言测试比较不同候选的含义。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2405.16755) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ShayanTalaei/CHESS) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p57"></a>

**[D-Bot: Database Diagnosis System using Large Language Models](https://doi.org/10.14778/3675034.3675043)**

PVLDB 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p57) · Paper

D-Bot 接收数据库告警，结合异常时段的运行指标和查询日志查找根因。系统先从诊断文档整理知识并登记工具，再按告警为不同领域的智能体检索相关知识与工具。各智能体用树搜索比较诊断路径，遇到多重原因时交叉复核，汇总证据、根因和处理建议形成报告。

[![D-Bot: Database Diagnosis System using Large Language Models · 图 3](../assets/papers/P57_fig3.png)](https://arxiv.org/pdf/2312.01454#page=4)

> **读图**　图 3 左侧准备文档和工具，中间按告警选择诊断路径。右侧的多位专家在汇总报告前交叉核对各自找到的原因。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3675034.3675043) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/DB-GPT) · [数据管理](topics/management.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p85"></a>

**[DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models](https://aclanthology.org/2024.emnlp-main.748/)**

EMNLP 2024 · Paper

DA-Code 把真实项目中的数据整理、探索性分析和机器学习任务放入可执行的工作环境。基线智能体 DA-Agent 读取任务与本地文件，通过 Bash、Python 和 SQL 检查数据、运行代码并依据反馈修正，最后提交结果文件或文本。评测脚本按输出类型核对表格和图表，或对机器学习指标做归一化评分。

[![DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models · 图 2](../assets/papers/P85_fig2.png)](https://aclanthology.org/2024.emnlp-main.748.pdf#page=3)

> **读图**　图 2 中，任务设计者同时准备数据、执行环境和评分脚本。另一位标注者再核对难度与评分规则，检查任务能否复现。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2024.emnlp-main.748/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/yiyihum/da-code) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [DA-Code](benchmarks.md#b24)

---

<a id="p96"></a>

**[CodeS: Towards Building Open-source Language Models for Text-to-SQL](https://doi.org/10.1145/3654930)**

SIGMOD 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p96) · Paper

CodeS 在代码模型上继续训练 SQL、自然语言和代码语料，再把与问题相关的表、字段和数据库取值组织成提示。进入新领域时，既可以从业务问题生成 SQL，也可以用查询模板反推问题。论文分别评估监督微调和少样本提示两种用法，并测试模型对数据库结构与问法变化的适应性。

[![CodeS: Towards Building Open-source Language Models for Text-to-SQL · 图 3](../assets/papers/P96_fig3.png)](https://arxiv.org/pdf/2402.16347#page=5)

> **读图**　图 3　预训练与数据库提示共同服务于微调和少样本推理。右上角展示了如何从自然语言问题或 SQL 模板扩充新领域样本。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3654930) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/codes) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p98"></a>

**[Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f53fd88a4340063ecd258c0ae9948b40-Abstract-Conference.html)**

ICLR 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p98) · Paper

Chain-of-Table 用一张随推理过程变化的表来保存中间结果。模型先根据问题、当前表格和操作历史选择函数，再生成参数并执行筛选、分组或排序。下一轮直接读取处理后的表，直到能回答问题或核实陈述。论文在 WikiTQ 和 TabFact 上分别评测这两项能力。

[![Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding · 图 2](../assets/papers/P98_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2024/file/f53fd88a4340063ecd258c0ae9948b40-Paper-Conference.pdf#page=5)

> **读图**　图 2　左侧根据表格和操作历史选择下一步函数，右侧为选定的函数填入参数。执行结果成为下一轮的输入。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f53fd88a4340063ecd258c0ae9948b40-Abstract-Conference.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p99"></a>

**[SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ac840df270ac537dd74530a15c332684-Abstract-Datasets_and_Benchmarks_Track.html)**

NeurIPS Datasets and Benchmarks 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p99) · Paper

SpreadsheetBench 从 Excel 论坛整理了 912 条操作指令，保留多表布局、格式等实际文件特征。作者为适合变换数据的题目构造多份测试文件，执行同一段代码并核对指定区域。评测既记录通过部分用例的得分，也统计所有用例都通过的指令比例。

[![SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation · 图 2](../assets/papers/P99_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2024/file/ac840df270ac537dd74530a15c332684-Paper-Datasets_and_Benchmarks_Track.pdf#page=4)

> **读图**　图 2　从论坛问题和原始附件出发，标注者整理输入、目标区域和参考答案，再改变数据，逐份执行并核对同一个解法。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ac840df270ac537dd74530a15c332684-Abstract-Datasets_and_Benchmarks_Track.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/SpreadsheetBench) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p101"></a>

**[DS-Agent: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](https://proceedings.mlr.press/v235/guo24b.html)**

ICML 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p101) · Paper

面对一个新的建模任务，DS-Agent 在开发阶段从 Kaggle 经验中检索相近案例，制定实验计划、运行代码并根据验证结果修改方案。部署时，它检索开发阶段积累的成功解法，按新任务改写代码。作者分别评估反复试验后的模型表现和一次生成就能完成任务的比例。

[![DS-Agent: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning · 图 3](../assets/papers/P101_fig3.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/guo24b/guo24b.pdf#page=4)

> **读图**　图 3　开发阶段围绕案例检索、代码执行和反馈修订展开。部署阶段从已经完成的实验中选择相似解法，直接改写为新任务的代码。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v235/guo24b.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/guosyjlu/DS-Agent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p112"></a>

**[Chorus: Foundation Models for Unified Data Discovery and Exploration](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf)**

PVLDB 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p112) · Paper

Chorus 把表格样本、元数据和任务示例交给同一模型，判断表的类别、标注列的语义类型或预测两张表可在哪些列上连接。系统核对输出是否符合本体或真实列名，发现虚构标签时用合法候选改写对话历史，再继续处理后续任务。

[![Chorus: Foundation Models for Unified Data Discovery and Exploration · 图 2](../assets/papers/P112_fig2.png)](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf#page=3)

> **读图**　图 2　表格样本和任务说明共同进入模型。检查器判断输出是否合法，发现无效标签时先修正上下文，减少错误向下一项任务传播。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/mkyl/CHORUS) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p113"></a>

**[OpenTab: Advancing Large Language Models as Open-domain Table Reasoners](https://proceedings.iclr.cc/paper_files/paper/2024/hash/055ff1d86ca33e84c744cf8cca65ec8f-Abstract-Conference.html)**

ICLR 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p113) · Paper

OpenTab 处理没有指定证据表的问答与事实核验。系统检索候选表和样本行，逐表生成从选列到聚合的多级 SQL，并按问题与 SQL 的相似度重排表。复杂查询失败或返回空结果时，系统回退到较简单的查询，再结合执行结果、表结构与样本行作答。

[![OpenTab: Advancing Large Language Models as Open-domain Table Reasoners · 图 1](../assets/papers/P113_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2024/file/055ff1d86ca33e84c744cf8cca65ec8f-Paper-Conference.pdf#page=2)

> **读图**　图 1　检索器找到相关表，行筛选器挑选样本，生成器编写 SQL。阅读模块用查询结果比较球员在两项赛事中的胜场。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/055ff1d86ca33e84c744cf8cca65ec8f-Abstract-Conference.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p117"></a>

**[Agent-OM: Leveraging LLM Agents for Ontology Matching](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf)**

PVLDB 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p117) · Paper

两套本体可能用不同名称或编码表达同一概念。Agent-OM 的检索智能体提取实体名称、词义、关系和元数据，写入关系库与向量库。匹配智能体融合多路检索排名、核验候选，再交换两套本体的角色，保留双向一致的映射。

[![Agent-OM: Leveraging LLM Agents for Ontology Matching · 图 1](../assets/papers/P117_fig1.png)](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf#page=3)

> **读图**　图 1　上下两个智能体共享关系库与向量库。分别以每套本体为起点执行后，合并工具取两次映射的交集。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/qzc438/ontology-llm) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p126"></a>

**[GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf)**

PVLDB 2024 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p126) · Paper

数据库有数百个配置参数，逐次运行工作负载寻找合适的取值组合代价高。GPTuner 用语言模型从手册和网页提取推荐值、上下界与特殊取值，再按目标负载筛选参数。优化器先在少量候选值上试运行，再沿用已经学到的性能模型，在更细的范围内搜索，以实际吞吐量或延迟选择配置。

[![GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization · 图 3](../assets/papers/P126_fig3.png)](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf#page=5)

> **读图**　图 3　上方将手册和网页中的参数建议整理为结构化记录，右侧按负载筛选参数并限定取值范围。左下方的优化器先粗搜再细搜，把实测表现最好的参数组合返回给用户。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/SolidLao/GPTuner) · [数据管理](topics/management.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="group-p07"></a>

## 2023

<a id="p07"></a>

**[RESDSQL: Decoupling Schema Linking and Skeleton Parsing for Text-to-SQL](https://arxiv.org/abs/2302.05965)**

AAAI 2023 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p07) · Paper

多表查询需要同时选对表和字段，还要确定如何组合 SQL 操作。RESDSQL 先根据问题给表和字段打分，筛选并排序后交给 T5。解码器先生成含关键字和占位符的查询骨架，再据此生成完整 SQL，最后从候选中选出第一条可执行的查询。

[![RESDSQL: Decoupling Schema Linking and Skeleton Parsing for Text-to-SQL · 图 2](../assets/papers/P07_fig2.png)](https://arxiv.org/pdf/2302.05965#page=3)

> **读图**　图 2 从下往上读。底部对表列排序，顶部先生成红色的 SQL 骨架，再补齐蓝色的查询细节。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2302.05965) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/RESDSQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p08"></a>

**[Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html)**

NeurIPS 2023 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p08) · Paper

BIRD 用真实数据库中的问题检验模型能否生成结果正确、执行高效的 SQL。题目要求模型处理带单位或格式不一致的字段值，并利用随题提供的领域知识。作者分别比较查询结果和执行耗时，用两项指标衡量模型在大型数据库上的表现。

[![Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs · 图 2](../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

> **读图**　图 2 将提问与编写 SQL 分给不同的标注者。两组人都要先通过各自的培训考核，才进入正式标注。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/AlibabaResearch/DAMO-ConvAI/tree/main/bird) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [BIRD](benchmarks.md#b04)

---

<a id="p09"></a>

**[StructGPT: A General Framework for Large Language Model to Reason over Structured Data](https://aclanthology.org/2023.emnlp-main.574/)**

EMNLP 2023 · Paper

StructGPT 为知识图谱、数据表和关系数据库提供不同的读取接口。模型先根据问题选取关系、表或字段，再读取相应记录，将返回的数据转成文本，继续取证或生成答案。在数据库任务中，这个过程最终输出可执行的 SQL。

[![StructGPT: A General Framework for Large Language Model to Reason over Structured Data · 图 1](../assets/papers/P09_fig1.png)](https://aclanthology.org/2023.emnlp-main.574.pdf#page=4)

> **读图**　图 1 底部的接口决定每次返回哪些数据。上方循环把返回值转成文本，让模型选择继续读取还是作答。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2023.emnlp-main.574/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCAIBox/StructGPT) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p93"></a>

**[DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction](https://papers.neurips.cc/paper_files/paper/2023/hash/72223cc66f63ca1aa59edaec1b3670e6-Abstract-Conference.html)**

NeurIPS 2023 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p93) · Paper

DIN-SQL 先识别问题涉及的表、字段和取值，再将查询分为简单、复杂但不嵌套、复杂且嵌套三类。不同类别使用不同示例和生成步骤，嵌套问题先求解子问题，最后由模型检查并修正 SQL。作者在 Spider 和 BIRD 上评测执行结果，并逐一移除模块考察各步骤的影响。

[![DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction · 图 2](../assets/papers/P93_fig2.png)](https://papers.neurips.cc/paper_files/paper/2023/file/72223cc66f63ca1aa59edaec1b3670e6-Paper-Conference.pdf#page=4)

> **读图**　图 2　字段匹配的结果进入分类与分解模块。三条生成路径对应三类查询，最后汇合到同一个纠错步骤。

[![](../assets/icons/file.svg) 论文原文](https://papers.neurips.cc/paper_files/paper/2023/hash/72223cc66f63ca1aa59edaec1b3670e6-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/MohammadrezaPourreza/Few-shot-NL2SQL-with-prompting) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p128"></a>

**[Dr.Spider: A Diagnostic Evaluation Benchmark towards Text-to-SQL Robustness](https://openreview.net/forum?id=Wc5bmZZU9cy)**

ICLR 2023 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p128) · Paper

Dr.Spider 从 Spider 开发集构造约 1.5 万对样例，覆盖数据库、自然语言问题和 SQL 三类变化。改列名或换种问法时，模型需要保持原有查询含义，而改变排序方向或返回数量时，问题和参考 SQL 同步修改，模型也应相应调整查询。研究者逐类比较改动前后的执行准确率，并统计原本答对的样例中还有多少能继续答对。

[![Dr.Spider: A Diagnostic Evaluation Benchmark towards Text-to-SQL Robustness · 图 1](../assets/papers/P128_fig1.png)](https://arxiv.org/pdf/2301.08881#page=2)

> **读图**　图 1　PICARD 原先能查出最年轻的三名获胜者及排名。改列名后模型遗漏限制，改问法后选错字段，要求返回八人时则把人数误解为年龄。

[![](../assets/icons/file.svg) 论文原文](https://openreview.net/forum?id=Wc5bmZZU9cy) · [![](../assets/icons/github.svg) 官方代码](https://github.com/awslabs/diagnostic-robustness-text-to-sql) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="group-p118"></a>

## 2022

<a id="p118"></a>

**[MultiHiertt: Numerical Reasoning over Multi Hierarchical Tabular and Textual Data](https://aclanthology.org/2022.acl-long.454/)**

ACL 2022 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p118) · Paper

MultiHiertt 从企业年报构建问答样本，为每道题标注支撑证据与推理步骤。例如，要计算上一年获得资金最多的部门销售额增加了多少，模型须先在资金表中确定部门，再到销售表中找到两年的对应数据。基线 MT2Net 将单元格与各级行列表头写成句子，连同正文检索证据，再选择抽取原文片段或生成并执行算术程序。

[![MultiHiertt: Numerical Reasoning over Multi Hierarchical Tabular and Textual Data · 图 3](../assets/papers/P118_fig3.png)](https://aclanthology.org/2022.acl-long.454.pdf#page=6)

> **读图**　图 3　左侧问题要求先按资金额确定部门，再计算销售额增量。检索模块从表格和正文筛选证据，右侧推理模块按答案类型选择片段抽取或程序计算。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2022.acl-long.454/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/psunlpgroup/MultiHiertt) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="group-p06"></a>

## 2021

<a id="p06"></a>

**[PICARD: Parsing Incrementally for Constrained Auto-Regressive Decoding from Language Models](https://aclanthology.org/2021.emnlp-main.779/)**

EMNLP 2021 · Paper

语言模型生成 SQL 时可能引用不存在的列，或把子句写错顺序。PICARD 在每一步生成时检查得分靠前的候选词元，逐步解析 SQL 前缀，排除违反词法、语法或表列引用规则的候选。作者在 Spider 和 CoSQL 上报告，加入这一步检查后，T5 的查询匹配率有所提高。

[![PICARD: Parsing Incrementally for Constrained Auto-Regressive Decoding from Language Models · 图 2](../assets/papers/P06_fig2.png)](https://aclanthology.org/2021.emnlp-main.779.pdf#page=2)

> **读图**　图 2 中，灰格表示候选未进入检查范围。红叉表示解析失败，绿勾表示保留原有模型分数。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2021.emnlp-main.779/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ServiceNow/picard) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p127"></a>

**[KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers](https://aclanthology.org/2021.acl-long.176/)**

ACL 2021 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p127) · Paper

KaggleDBQA 从八个真实数据库收集问题，保留缩写列名和领域编码，让提问者看列说明和样本行，避免直接照抄原列名。研究者将列说明拼到列名后，重新计算问题与列的匹配关系，再用其他数据库做领域适配，用少量目标库样例微调。实验在同一测试集上分别比较这些步骤，检查模型能否选对字段并补齐隐含条件。

[![KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers · 图 1](../assets/papers/P127_fig1.png)](https://aclanthology.org/2021.acl-long.176.pdf#page=2)

> **读图**　图 1　要找出威斯康星州获得联邦拨款最多的学区，先按州代码连接两张表，再用列说明将拨款总额对应到 t_fed_rev，降序排列并取第一行。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2021.acl-long.176/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="group-p05"></a>

## 2020

<a id="p05"></a>

**[RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers](https://aclanthology.org/2020.acl-main.677/)**

ACL 2020 [<img src="../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](ccf-a.md#p05) · Paper

RAT-SQL 将自然语言问题转换为 SQL，重点解决模型面对未见过的数据库时如何选对表和字段。它把问题中的词与表名、字段名及字段取值相匹配，再通过关系感知自注意力将这些线索与表的主外键关系共同编码。树形解码器利用编码结果选择表和字段，按 SQL 语法生成查询。

[![RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers · 图 4](../assets/papers/P05_fig4.png)](https://aclanthology.org/2020.acl-main.677.pdf#page=6)

> **读图**　图 4 的树展开到 WHERE 时，解码器用下方的问题与字段表示给各列打分，决定条件落在哪一列。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2020.acl-main.677/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Microsoft/rat-sql) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="group-p03"></a>

## 2019

<a id="p03"></a>

**[CoSQL: A Conversational Text-to-SQL Challenge Towards Cross-Domain Natural Language Interfaces to Databases](https://aclanthology.org/D19-1204/)**

EMNLP-IJCNLP 2019 · Paper

多轮查数时，用户可能省略上文提过的条件，也可能中途改变查询范围。CoSQL 收集了用户与 SQL 专家的对话，记录专家如何追问含糊的需求、执行查询并解释结果。作者在训练时未见过的数据库上分别评测模型能否识别用户意图、结合对话历史生成 SQL，以及用自然语言说明查询和结果。

[![CoSQL: A Conversational Text-to-SQL Challenge Towards Cross-Domain Natural Language Interfaces to Databases · 图 1](../assets/papers/P03_fig1.png)](https://aclanthology.org/D19-1204.pdf#page=1)

> **读图**　图 1 中，用户确认仍只考虑有电视休息室的宿舍后，专家用 EXCEPT 排除其中有自习室的宿舍。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/D19-1204/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

提出评测 [CoSQL](benchmarks.md#b03)

---

<a id="p04"></a>

**[Representing Schema Structure with Graph Neural Networks for Text-to-SQL Parsing](https://aclanthology.org/P19-1448/)**

ACL 2019 · Paper

相似的问题在不同数据库中可能需要连接不同的表。作者把表和字段表示为图节点，用边记录字段归属和主外键关系，再根据问题给节点加权。解码器结合图中的关联和已选的表与字段，决定接下来引用哪些表和字段。作者在 Spider 开发集上观察到，准确率的提升主要来自多表查询。

[![Representing Schema Structure with Graph Neural Networks for Text-to-SQL Parsing · 图 3](../assets/papers/P04_fig3.png)](https://aclanthology.org/P19-1448.pdf#page=3)

> **读图**　图 3 从已选的学期表出发。要统计注册人数，解码器还需沿外键找到记录学生与学期对应关系的中间表。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/P19-1448/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/benbogin/spider-schema-gnn) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="group-p02"></a>

## 2018

<a id="p02"></a>

**[Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task](https://aclanthology.org/D18-1425/)**

EMNLP 2018 · Paper

Spider 用来检验模型能否在训练时未见过的数据库上生成复杂 SQL。作者围绕 200 个多表数据库人工编写并复核问题与查询，覆盖多表连接、分组和嵌套查询。将同一数据库的所有问题分到同一集合后，论文测试的六种模型的整条 SQL 精确匹配率都低于按样例随机划分时的结果。

[![Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task · 图 2](../assets/papers/P02_fig2.png)](https://aclanthology.org/D18-1425.pdf#page=3)

> **读图**　图 2 把 SQL 复核与问句改写分开。前者检查查询逻辑，后者检查自然语言是否准确表达了查询意图。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/D18-1425/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [Spider](benchmarks.md#b02)

---

<a id="group-p01"></a>

## 2017

<a id="p01"></a>

**[Seq2SQL: Generating Structured Queries from Natural Language Using Reinforcement Learning](https://arxiv.org/abs/1709.00103)**

arXiv 2017 · Paper

Seq2SQL 根据一个自然语言问题和一张表的列名生成 SQL。它分别选择聚合操作和目标列，再生成 WHERE 筛选条件。由于交换多个 AND 条件的顺序不影响结果，作者在训练时执行生成的 SQL，用结果是否正确来指导条件生成，并在 WikiSQL 上测试模型能否查询未见过的表。

[![Seq2SQL: Generating Structured Queries from Natural Language Using Reinforcement Learning · 图 3](../assets/papers/P01_fig3.png)](https://arxiv.org/pdf/1709.00103#page=3)

> **读图**　图 3 中的车手姓名决定筛选条件。要数出结果，模型还要分别选出 COUNT 和被统计的 Engine 列。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/1709.00103) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

提出评测 [WikiSQL](benchmarks.md#b01)

---
