<a id="top"></a>

# <img src="../../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解与知识对齐 · Data Understanding & Grounding

[返回目录](../../README.md) · 共 89 条 · 主主题 37 条 · 关联 52 条

> **如何找到相关数据源、表和字段，并结合业务知识确认取值与指标口径？**
>
> 数据发现定位来源，结构匹配确定表、字段与连接路径，取值匹配确认具体编码。指标定义属于业务语义，将定义转成可执行查询属于查询编译。

[数据发现与数据源定位 (11)](#data-discovery) · [数据库结构匹配 (35)](#schema-linking) · [实体与取值匹配 (17)](#value-linking) · [上下文工程与知识检索 (38)](#context-engineering) · [业务语义与语义层 (19)](#semantic-layer) · [知识图谱与本体 (8)](#ontology)

<a id="data-discovery"></a>

## 数据发现与数据源定位 · Data Discovery & Source Retrieval

哪些数据库、表、文件或 API 包含所需数据？

<a id="item-i24"></a>

**[QueryGPT – Natural Language to SQL Using Generative AI](../reports.md#i24)**

报告 · Uber

随着 QueryGPT 收录的表和 SQL 示例增多，Uber 发现，直接用用户问题检索相似表结构和示例时，生成的 SQL 准确率下降。团队改为先按业务意图缩小检索范围，再让用户确认候选表，最后裁去宽表中的无关字段。评测时，团队还用人工核定的意图和表替换系统的选择，检查在输入正确的条件下，生成器仍会犯哪些错。

[![QueryGPT – Natural Language to SQL Using Generative AI · 核心图](../../assets/reports/I24.png)](https://tb-static.uber.com/prod/udam-assets/5ea07979-5144-470c-917e-21e634154bdd.png)

[![](../../assets/icons/file.svg) 报告原文](https://www.uber.com/us/en/blog/query-gpt/) · 主主题 · [数据发现与数据源定位](#data-discovery) · [上下文工程与知识检索](#context-engineering) · [数据库结构匹配](#schema-linking)

---

<a id="item-o09"></a>

**[LlamaIndex · SQL 检索与联合查询](../projects.md#o09)**

项目

LlamaIndex 的表检索组件把各表的结构和说明建成索引，按问题选出相关表，再把表结构和可选的样例行、列值交给模型生成 SQL，避免把整个库的表结构塞进提示词。联合查询引擎还能用 SQL 查出的实体改写问题，例如先找出人口最多的城市，再查该市的文化活动，最后合并数据库和文档两边的回答。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/run-llama/llama_index) · 主主题 · [数据发现与数据源定位](#data-discovery) · [实体与取值匹配](#value-linking)

---

<a id="item-p113"></a>

**[OpenTab: Advancing Large Language Models as Open-domain Table Reasoners](../papers.md#p113)**

**ICLR 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p113) · Paper

OpenTab 处理没有指定证据表的问答与事实核验。系统检索候选表和样本行，逐表生成从选列到聚合的多级 SQL，并按问题与 SQL 的相似度重排表。复杂查询失败或返回空结果时，系统回退到较简单的查询，再结合执行结果、表结构与样本行作答。

[![OpenTab: Advancing Large Language Models as Open-domain Table Reasoners · 图 1](../../assets/papers/P113_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2024/file/055ff1d86ca33e84c744cf8cca65ec8f-Paper-Conference.pdf#page=2)

> **读图**　图 1　检索器找到相关表，行筛选器挑选样本，生成器编写 SQL。阅读模块用查询结果比较球员在两项赛事中的胜场。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/055ff1d86ca33e84c744cf8cca65ec8f-Abstract-Conference.html) · 关联 · [数据发现与数据源定位](#data-discovery)

---

<a id="item-p120"></a>

**[KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes](../papers.md#p120)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p120) · Paper

KramaBench 从六个领域的 24 个数据源收集约 1,700 份文件，设计了 104 道需要跨文件查找、清洗、整合和分析的题目。研究者为每题独立复现解法，从参考流程中提取必要操作，再把这些操作改写成可单独作答的子题。评测分别检查最终答案、生成流程对必要操作的覆盖率，以及给定子题时的实现能力，并对比自行找文件与直接提供相关文件两种条件。

[![KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes · 图 3](../../assets/papers/P120_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7132f7446c0d61726c523a1af7a6a74-Paper-Conference.pdf#page=5)

> **读图**　图 3　完整任务的答案与参考答案比对，生成流程按必要操作的覆盖率评价。将这些操作拆成独立子题再测，可以检查系统能否实现指定步骤。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/Kramabench) · 关联 · [数据发现与数据源定位](#data-discovery)

---

<a id="item-i16"></a>

**[The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents](../reports.md#i16)**

报告 · ClickHouse

ClickHouse 从内部分析助手的日志中筛出 201 道业务题，把脱敏后的实体植入保留原表关系的合成数仓，让 29 个模型自行找表、多轮查询。三种模型独立求解，以多数一致的结果为参考。评审团结合结果集比对和文字答案判分，团队再按轮次、耗时和估算费用比较模型，并检查模型是否查到目标表、分析计划是否出错。

[![The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents · 核心图](../../assets/reports/I16.png)](https://clickhouse.com/uploads/jury_scoring_136c3e4d58.png)

[![](../../assets/icons/file.svg) 报告原文](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist) · 关联 · [数据发现与数据源定位](#data-discovery)

---

<a id="item-o25"></a>

**[MCP Toolbox for Databases](../projects.md#o25)**

项目

MCP Toolbox 把数据库连接和工具定义集中在服务端，多个智能体可以复用同一套查询。以 PostgreSQL 为例，开发者可把酒店名称匹配规则写入 SQL，智能体只传酒店名，服务端按声明绑定参数并通过连接池执行。开发助手还可加载另一组工具，自行提交 SQL、检查查询计划或查看锁。

[![MCP Toolbox for Databases · 核心图](../../assets/projects/O25.png)](https://github.com/googleapis/mcp-toolbox/blob/5224f42ed68e70309192d64c98d890af16bf8454/docs/en/documentation/introduction/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/googleapis/mcp-toolbox) · 关联 · [数据发现与数据源定位](#data-discovery)

**同页相关资料**

- [LinkAlign: Scalable Schema Linking for Real-World Large-Scale Multi-Database Text-to-SQL](#item-p16) · EMNLP 2025
- [Chorus: Foundation Models for Unified Data Discovery and Exploration](#item-p112) · PVLDB 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p112)
- [Introducing DataHub Analytics Agent](#item-i22) · DataHub
- [LinkAlign](#item-o15)
- [DataHub Analytics Agent](#item-o21)

[↑ 返回主题导航](#top)

<a id="schema-linking"></a>

## 数据库结构匹配 · Schema Linking

问题中的概念对应哪些表和字段，表之间应沿哪些键关联？

<a id="item-p04"></a>

**[Representing Schema Structure with Graph Neural Networks for Text-to-SQL Parsing](../papers.md#p04)**

**ACL 2019** · Paper

相似的问题在不同数据库中可能需要连接不同的表。作者把表和字段表示为图节点，用边记录字段归属和主外键关系，再根据问题给节点加权。解码器结合图中的关联和已选的表与字段，决定接下来引用哪些表和字段。作者在 Spider 开发集上观察到，准确率的提升主要来自多表查询。

[![Representing Schema Structure with Graph Neural Networks for Text-to-SQL Parsing · 图 3](../../assets/papers/P04_fig3.png)](https://aclanthology.org/P19-1448.pdf#page=3)

> **读图**　图 3 从已选的学期表出发。要统计注册人数，解码器还需沿外键找到记录学生与学期对应关系的中间表。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/P19-1448/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/benbogin/spider-schema-gnn) · 主主题 · [数据库结构匹配](#schema-linking)

---

<a id="item-p05"></a>

**[RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers](../papers.md#p05)**

**ACL 2020** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p05) · Paper

RAT-SQL 将自然语言问题转换为 SQL，重点解决模型面对未见过的数据库时如何选对表和字段。它把问题中的词与表名、字段名及字段取值相匹配，再通过关系感知自注意力将这些线索与表的主外键关系共同编码。树形解码器利用编码结果选择表和字段，按 SQL 语法生成查询。

[![RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers · 图 4](../../assets/papers/P05_fig4.png)](https://aclanthology.org/2020.acl-main.677.pdf#page=6)

> **读图**　图 4 的树展开到 WHERE 时，解码器用下方的问题与字段表示给各列打分，决定条件落在哪一列。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2020.acl-main.677/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Microsoft/rat-sql) · 主主题 · [数据库结构匹配](#schema-linking) · [实体与取值匹配](#value-linking)

---

<a id="item-p16"></a>

**[LinkAlign: Scalable Schema Linking for Real-World Large-Scale Multi-Database Text-to-SQL](../papers.md#p16)**

**EMNLP 2025** · Paper

多个数据库里常有名称相近的表和字段。LinkAlign 根据用户问题反复检索候选库，利用检索结果改写问题并补查，过滤无关库，再从目标库中选出表和字段，供下游模型生成 SQL。各步骤既可按固定流程执行，也可由多个智能体协作完成。

[![LinkAlign: Scalable Schema Linking for Real-World Large-Scale Multi-Database Text-to-SQL · 图 1](../../assets/papers/P16_fig1.png)](https://aclanthology.org/2025.emnlp-main.51.pdf#page=4)

> **读图**　图 1 左下方标出了交接点。LinkAlign 交给下游模型的是选中的库、表和字段，后续模型据此编写 SQL。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.emnlp-main.51/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Satissss/LinkAlign) · 主主题 · [数据库结构匹配](#schema-linking) · [数据发现与数据源定位](#data-discovery)

---

<a id="item-p18"></a>

**[DSR-SQL: Dual-Schema Reasoning for Text-to-SQL and PI-MCE Optimized Schema Linking](../papers.md#p18)**

**EMNLP 2026** · Paper

小模型生成 SQL 时，先筛表可能漏掉关键表，保留完整库结构又会引入干扰。DSR-SQL 分别基于筛选后的库结构和完整结构生成候选查询，利用执行反馈修正，再选择或合并结果。作者还调整了表选择器的训练目标，让同一组表的不同排列得到相同处理。

[![DSR-SQL: Dual-Schema Reasoning for Text-to-SQL and PI-MCE Optimized Schema Linking · 图 2](../../assets/papers/P18_fig2.png)](https://aclanthology.org/2026.emnlp-main.1688.pdf#page=3)

> **读图**　图 2 的 B 区保留两条生成路径。即使筛表器漏掉关键表，使用完整结构的分支仍可提供另一条候选查询。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1688/) · 主主题 · [数据库结构匹配](#schema-linking)

---

<a id="item-p24"></a>

**[Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge](../papers.md#p24)**

**Findings of EMNLP 2026** · Paper

作者构建 BIRD-Ent 和 Spider-Ent，将原有评测扩展到企业级的海量候选库表、复杂表结构和分散业务知识场景，每个问题面对超过 4,000 列的检索范围。配套 DRAG 框架分别检索表结构和业务知识，再生成 SQL，以评估模型在大规模检索与复杂查询中的表现。

[![Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge · 图 2](../../assets/papers/P24_fig2.png)](https://aclanthology.org/2026.findings-emnlp.1971.pdf#page=3)

> **读图**　图 2 依次增加相似表、改写名称、把知识移入文档。三个步骤分别增加选表、识别字段和查找规则的难度。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-emnlp.1971/) · 主主题 · [数据库结构匹配](#schema-linking) · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p55"></a>

**[CHESS: Contextual Harnessing for Efficient SQL Synthesis](../papers.md#p55)**

**arXiv 2024** · Paper

CHESS 从问题中提取关键词，在数据库中查找对应取值，并从目录中检索字段解释。面对大型数据库，它先筛列、选表，再确定生成 SQL 所需的字段。候选查询若报错或返回空集，模型会依据执行反馈修订。在算力充足的配置中，模型还会针对候选间的语义差异编写自然语言测试，选出通过测试最多的查询。

[![CHESS: Contextual Harnessing for Efficient SQL Synthesis · 图 2](../../assets/papers/P55_fig2.png)](https://arxiv.org/pdf/2405.16755#page=5)

> **读图**　图 2 围绕最快圈速查询展开。前段用取值和字段说明缩小范围，后段用自然语言测试比较不同候选的含义。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2405.16755) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ShayanTalaei/CHESS) · 主主题 · [数据库结构匹配](#schema-linking) · [上下文工程与知识检索](#context-engineering) · [实体与取值匹配](#value-linking)

---

<a id="item-p112"></a>

**[Chorus: Foundation Models for Unified Data Discovery and Exploration](../papers.md#p112)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p112) · Paper

Chorus 把表格样本、元数据和任务示例交给同一模型，判断表的类别、标注列的语义类型或预测两张表可在哪些列上连接。系统核对输出是否符合本体或真实列名，发现虚构标签时用合法候选改写对话历史，再继续处理后续任务。

[![Chorus: Foundation Models for Unified Data Discovery and Exploration · 图 2](../../assets/papers/P112_fig2.png)](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf#page=3)

> **读图**　图 2　表格样本和任务说明共同进入模型。检查器判断输出是否合法，发现无效标签时先修正上下文，减少错误向下一项任务传播。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/mkyl/CHORUS) · 主主题 · [数据库结构匹配](#schema-linking) · [知识图谱与本体](#ontology) · [数据发现与数据源定位](#data-discovery)

---

<a id="item-o15"></a>

**[LinkAlign](../projects.md#o15)**

项目

LinkAlign 为多库 Text-to-SQL 提供选库和字段匹配工具。程序先用原问题检索建表语句，再让模型根据命中内容推断缺失信息，补写问题后继续检索。补查时可按文件名排除已命中的库，或只跳过看过的文本块。调用方可用多库模板选出一个库，再把该库的建表语句交给模型，提取生成 SQL 所需的表名和列名。

[![LinkAlign · 核心图](../../assets/projects/O15.png)](https://raw.githubusercontent.com/Satissss/LinkAlign/c036f38e0930843de9f000bf69b0bf79df79733a/images/Overview1.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Satissss/LinkAlign) · 主主题 · [数据库结构匹配](#schema-linking) · [数据发现与数据源定位](#data-discovery)

---

<a id="item-b09"></a>

**[BIRD-Ent](../benchmarks.md#b09)**

评测 · [提出论文 · Findings of EMNLP 2026](../papers.md#p24)

BIRD-Ent 从 BIRD 扩展出包含大量候选表的数据库环境，把解题所需的外部知识拆入文档。系统需要同时找到相关表和业务规则，再生成 SQL。

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent) · 主主题 · [数据库结构匹配](#schema-linking) · [上下文工程与知识检索](#context-engineering)

---

<a id="item-b10"></a>

**[Spider-Ent](../benchmarks.md#b10)**

评测 · [提出论文 · Findings of EMNLP 2026](../papers.md#p24)

Spider-Ent 从 Spider 构建更大的候选表集合，引入分层命名、缩写和冗余表列，考查模型在相似结构中定位字段并生成 SQL 的能力。

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent) · 主主题 · [数据库结构匹配](#schema-linking)

---

<a id="item-p07"></a>

**[RESDSQL: Decoupling Schema Linking and Skeleton Parsing for Text-to-SQL](../papers.md#p07)**

**AAAI 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p07) · Paper

多表查询需要同时选对表和字段，还要确定如何组合 SQL 操作。RESDSQL 先根据问题给表和字段打分，筛选并排序后交给 T5。解码器先生成含关键字和占位符的查询骨架，再据此生成完整 SQL，最后从候选中选出第一条可执行的查询。

[![RESDSQL: Decoupling Schema Linking and Skeleton Parsing for Text-to-SQL · 图 2](../../assets/papers/P07_fig2.png)](https://arxiv.org/pdf/2302.05965#page=3)

> **读图**　图 2 从下往上读。底部对表列排序，顶部先生成红色的 SQL 骨架，再补齐蓝色的查询细节。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2302.05965) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/RESDSQL) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p26"></a>

**[Structure-Guided Large Language Models for Text-to-SQL Generation](../papers.md#p26)**

**ICML 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p26) · Paper

SGU-SQL 分别将用户问题的句法与语义依赖、数据库的表列关系表示为图，再对齐问题中的概念与库表。系统按 SQL 语法把复杂查询拆成子任务，将相关结构和子任务写入提示，指导语言模型生成完整查询。

[![Structure-Guided Large Language Models for Text-to-SQL Generation · 图 1](../../assets/papers/P26_fig1.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhang25k/zhang25k.pdf#page=3)

> **读图**　图 1 左侧的两张图分别描述问题和库表。对齐后的节点关系进入右侧的子任务提示，用来确定每步涉及的字段。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/zhang25k.html) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p31"></a>

**[MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL](../papers.md#p31)**

**ICML 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p31) · Paper

面对涉及多表连接和子查询的问题，MARS-SQL 用三个智能体分担表列筛选、SQL 生成和候选验证。生成智能体通过多轮强化学习，学会执行中间查询并依据返回值或错误调整下一步。验证智能体读入问题和完整交互轨迹，按判为正确的平均概率排序，返回得分最高的轨迹中的 SQL。

[![MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL · 图 2](../../assets/papers/P31_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yang26dh/yang26dh.pdf#page=3)

> **读图**　图 2 中，生成智能体与数据库的多轮交互形成多条轨迹。验证智能体比较完整轨迹，再从得分最高的一条取出 SQL。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/yang26dh.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/YangHaolin0526/MARS-SQL) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p36"></a>

**[Reliable Text-to-SQL with Adaptive Abstention](../papers.md#p36)**

**PACMMOD (SIGMOD) 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p36) · Paper

当同一个词可能指向不同表或列时，RTS 在选择表和列的过程中识别容易出错的位置。它用共形预测校准语言模型各隐藏层的分类器，汇总预测后定位有疑问的表或列。系统可以暂停作答，也可以请用户确认候选项，再将选中的表和列交给 SQL 生成模型。

[![Reliable Text-to-SQL with Adaptive Abstention · 图 2](../../assets/papers/P36_fig2.png)](https://arxiv.org/pdf/2501.10858#page=2)

> **读图**　图 2 中的 race 有多种解释。三个分支分别展示暂停作答、请用户核实表名，以及让用户从候选项中给出线索。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709719) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p39"></a>

**[OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision](../papers.md#p39)**

**PVLDB 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p39) · Paper

只有问题和标准 SQL 的训练样本，难以教会模型如何筛选字段和比较候选查询。OpenSQL 从这些样本合成表列选择、不同 SQL 写法和候选比较的训练数据。推理时，模型先筛表再细查字段，按公用表表达式、子查询和普通查询等写法生成候选，逐对检查子句和语义，选出最终 SQL。

[![OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision · 图 1](../../assets/papers/P39_fig1.png)](https://www.vldb.org/pvldb/vol19/p1628-li.pdf#page=3)

> **读图**　图 1 上方把多种 SQL 写法送入两两比较，下方标明各环节的训练样本来源。两部分对照可看出比较器怎样获得监督信号。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3801059.3801074) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/OpenSQL) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p42"></a>

**[AgentSM: Semantic Memory for Agentic Text-to-SQL](../papers.md#p42)**

**arXiv 2026** · Paper

AgentSM 针对同一数据库上的查询智能体反复查表、试查和验证的问题，将既有或离线合成的执行轨迹整理为可解释、可复用的结构化程序，而非仅保存原始对话或操作日志。智能体利用这些语义记忆指导后续的库表探索、查询执行及验证，减少重复交互，并在 Spider 2.0 上评估准确率、Token 用量和轨迹长度。

[![AgentSM: Semantic Memory for Agentic Text-to-SQL · 图 3](../../assets/papers/P42_fig3.png)](https://arxiv.org/pdf/2601.15709#page=4)

> **读图**　图 3 左侧把历史轨迹拆段保存，右侧先检索同库经验，再进行本轮表列匹配。复用的操作仍需在当前问题下执行和验证。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2601.15709) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p47"></a>

**[A Survey on Employing Large Language Models for Text-to-SQL Tasks](../papers.md#p47)**

**ACM Computing Surveys 2025** · Paper

这篇综述沿提示工程和微调两条路线梳理大语言模型如何把问题转成 SQL。前者按输入准备、推理生成和结果处理拆解，后者按训练目标、训练方法、数据来源和模型评估组织。作者对照 Spider 1.0、BIRD 和 Spider 2.0 榜单，讨论表与列的匹配、候选纠错和执行反馈在不同任务中的作用。

[![A Survey on Employing Large Language Models for Text-to-SQL Tasks · 图 1](../../assets/papers/P47_fig1.png)](https://arxiv.org/pdf/2407.15186#page=3)

> **读图**　图 1 左侧关注推理时怎样组合问题、库表和示例，右侧关注怎样准备训练数据并评估微调后的模型。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3737873) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p54"></a>

**[ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration](../papers.md#p54)**

**arXiv 2025** · Paper

面对包含大量相似表和嵌套字段的数据库，ReFoRCE 先合并相似表的结构说明，必要时再筛选相关表。模型并行生成多条 SQL，依据执行反馈修正后对结果投票。若最高票并列，智能体才额外查询字段的类型和取值，再生成候选并投票决定答案。

[![ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration · 图 1](../../assets/papers/P54_fig1.png)](https://arxiv.org/pdf/2502.00675#page=2)

> **读图**　图 1 的港口例子中，首轮投票未能选出答案。系统随后检查列值，修正候选并重新投票，额外探查由平票触发。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2502.00675) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Snowflake-Labs/ReFoRCE) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p56"></a>

**[MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL](../papers.md#p56)**

**COLING 2025** · Paper

复杂问题涉及多步计算，过长的数据库模式还会把无关列带入 SQL。MAC-SQL 在模式过长时先筛选相关表和字段，再把问题拆成子问题，逐步合成查询。修正智能体调用 SQLite 检查查询并根据反馈改写错误 SQL。作者还用三个角色的指令样本微调 Code Llama，得到 SQL-Llama。

[![MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL · 图 2](../../assets/papers/P56_fig2.png)](https://aclanthology.org/2025.coling-main.36.pdf#page=2)

> **读图**　图 2 中，Selector 控制输入规模，Decomposer 组合子查询，Refiner 再利用数据库反馈改写生成结果。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.coling-main.36/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/wbbeyourself/MAC-SQL) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p75"></a>

**[A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark](../papers.md#p75)**

**arXiv 2026** · Paper

企业系统把工单等对象存成嵌套字段，并通过多种关系连接，生成 SQL 时容易漏表或重复计数。作者构建 DevRev NL2SQL 基准，并设计每次只生成一条候选 SQL 的智能体。它按需读取子字段信息，执行前检查连接和聚合粒度，失败后根据错误类型与尝试记录补查表结构或修正查询。

[![A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark · 图 1](../../assets/papers/P75_fig1.png)](https://arxiv.org/pdf/2609.04641#page=5)

> **读图**　图 1 先区分离线目录整理和在线生成。沿在线流程的反馈箭头，可以看出哪些错误需要重新读取更多字段信息。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2609.04641) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p76"></a>

**[APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL](../papers.md#p76)**

**KDD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p76) · Paper

表名和字段说明难以确定实际存储格式时，APEX-SQL 先把问题写成逻辑计划，筛出候选字段并并行试查，核实列的作用和跨表连接关系。生成查询时，系统按计划涉及的操作检索检查事项，例如排序前检查空值。智能体根据试查结果调整计划、生成候选并确认 SQL。

[![APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL · 图 2](../../assets/papers/P76_fig2.png)](https://arxiv.org/pdf/2602.16720#page=4)

> **读图**　图 2 上半部用逻辑计划指导表列探查，下半部根据具体操作检索编写提示，再用试查证据核对最终 SQL。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818075) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Tencent/APEX-SQL-Project) · 关联 · [数据库结构匹配](#schema-linking) · [实体与取值匹配](#value-linking)

---

<a id="item-p93"></a>

**[DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction](../papers.md#p93)**

**NeurIPS 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p93) · Paper

DIN-SQL 先识别问题涉及的表、字段和取值，再将查询分为简单、复杂但不嵌套、复杂且嵌套三类。不同类别使用不同示例和生成步骤，嵌套问题先求解子问题，最后由模型检查并修正 SQL。作者在 Spider 和 BIRD 上评测执行结果，并逐一移除模块考察各步骤的影响。

[![DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction · 图 2](../../assets/papers/P93_fig2.png)](https://papers.neurips.cc/paper_files/paper/2023/file/72223cc66f63ca1aa59edaec1b3670e6-Paper-Conference.pdf#page=4)

> **读图**　图 2　字段匹配的结果进入分类与分解模块。三条生成路径对应三类查询，最后汇合到同一个纠错步骤。

[![](../../assets/icons/file.svg) 论文原文](https://papers.neurips.cc/paper_files/paper/2023/hash/72223cc66f63ca1aa59edaec1b3670e6-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/MohammadrezaPourreza/Few-shot-NL2SQL-with-prompting) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p96"></a>

**[CodeS: Towards Building Open-source Language Models for Text-to-SQL](../papers.md#p96)**

**SIGMOD 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p96) · Paper

CodeS 在代码模型上继续训练 SQL、自然语言和代码语料，再把与问题相关的表、字段和数据库取值组织成提示。进入新领域时，既可以从业务问题生成 SQL，也可以用查询模板反推问题。论文分别评估监督微调和少样本提示两种用法，并测试模型对数据库结构与问法变化的适应性。

[![CodeS: Towards Building Open-source Language Models for Text-to-SQL · 图 3](../../assets/papers/P96_fig3.png)](https://arxiv.org/pdf/2402.16347#page=5)

> **读图**　图 3　预训练与数据库提示共同服务于微调和少样本推理。右上角展示了如何从自然语言问题或 SQL 模板扩充新领域样本。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3654930) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/codes) · 关联 · [数据库结构匹配](#schema-linking) · [实体与取值匹配](#value-linking)

---

<a id="item-p108"></a>

**[Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models](../papers.md#p108)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p108) · Paper

面对陌生数据库，TiInsight 先从列到表再到整个库逐层归纳数据含义。系统用这些摘要识别歧义并拆解问题，筛出相关表列后生成 SQL，再根据执行计划与运行反馈修正查询。TiChart 根据结果列的类型和绘图规则选择图表。

[![Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models · 图 1](../../assets/papers/P108_fig1.png)](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf#page=3)

> **读图**　图 1　左侧按列、表、库汇总数据上下文。右侧自下而上展示问题拆解、TiSQL 查询与 TiChart 可视化。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-p129"></a>

**[ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL](../papers.md#p129)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p129) · Paper

ROUTE 研究如何让小型开源模型在生成 SQL 时减少选错表列和写错子句的情况。作者从问题与 SQL 配对中构建四类训练样本，让同一个模型学习表列匹配、查询生成、纠错与续写。推理时，模型合并直接选出的表列与初稿引用的表列，生成并检查查询，对涉及三张及以上表的查询再尝试截断续写。

[![ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL · 图 1](../../assets/papers/P129_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/212b143b5a5d6b88feb0fb1441b9756e-Paper-Conference.pdf#page=3)

> **读图**　图 1　左侧将过滤和合成后的样例用于四项任务的联合微调。右侧展示从表列匹配到查询纠错的流程，涉及超过两张表的查询还进入续写分支。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/212b143b5a5d6b88feb0fb1441b9756e-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/D2I-ai/Route) · 关联 · [数据库结构匹配](#schema-linking)

---

<a id="item-o03"></a>

**[XiYan-SQL](../projects.md#o03)**

项目

XiYan-SQL 先检索与问题相关的列和值，用 M-Schema 表示筛选后的表结构。多路生成器分别依靠微调学到的语法偏好和检索到的示例生成 SQL。检索示例时，系统把同类实体替换成统一标记，避免地名等词掩盖问题结构。模型依据执行结果或报错修订各条候选，再由专门微调的选择器比较不同结果对应的 SQL。

[![XiYan-SQL · 核心图](../../assets/projects/O03.png)](https://raw.githubusercontent.com/XGenerationLab/XiYan-SQL/603dedac706d57ece47bc30d02f90744a537b6a0/XiYan-SQL%E4%B8%AD%E6%96%87%E7%89%88.pdf#page=3)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/XGenerationLab/XiYan-SQL) · 关联 · [数据库结构匹配](#schema-linking) · [实体与取值匹配](#value-linking)

---

<a id="item-o26"></a>

**[APEX-SQL](../projects.md#o26)**

项目

APEX-SQL 在匹配表列和生成 SQL 时都让智能体查询数据库，检验对字段用途和取值格式的假设。模型先把问题拆成不依赖具体表名的计算步骤，再按表并行探查，汇总证据选出所需字段。生成阶段，程序按计划中的关键词匹配 SQL 编写提示，智能体根据查询结果和报错决定继续探查、修改候选或确认答案。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Tencent/APEX-SQL-Project) · 关联 · [数据库结构匹配](#schema-linking)

**同页相关资料**

- [From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data](#item-p20) · EMNLP Industry 2026
- [ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases](#item-p21) · ACL System Demonstrations 2025
- [DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning](#item-p87) · SIGMOD 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p87)
- [KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers](#item-p127) · ACL 2021 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p127)
- [Conversational Analytics in Looker overview](#item-i04) · Google Cloud
- [QueryGPT – Natural Language to SQL Using Generative AI](#item-i24) · Uber
- [Dataherald](#item-o04)
- [SQLBot](#item-o23)

[↑ 返回主题导航](#top)

<a id="value-linking"></a>

## 实体与取值匹配 · Entity & Value Linking

用户提到的实体、别名或类别在数据中用什么值或编码表示？

<a id="item-p19"></a>

**[Comparison and Analysis of Value Linking in Text-to-SQL Systems [Experiments & Analysis]](../papers.md#p19)**

**PACMMOD (SIGMOD) 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p19) · Paper

值链接解决的问题是把用户说的值对应到数据库中实际存储的值。作者按引用识别、值检索和过滤等步骤比较现有方法，并构建 VLD-Bench，用 18 类词法或语义差异检验模型在表达变化后能否找到正确取值并生成 SQL。

[![Comparison and Analysis of Value Linking in Text-to-SQL Systems [Experiments & Analysis] · 图 1](../../assets/papers/P19_fig1.png)](https://darelab.athenarc.gr/assets/pdf/value_linking.pdf#page=5)

> **读图**　图 1 把识别问题中的取值、查找库内候选和过滤候选分开。虚线框中的索引构建和候选过滤是可选步骤。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3802029) · 主主题 · [实体与取值匹配](#value-linking)

---

<a id="item-p20"></a>

**[From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data](../papers.md#p20)**

**EMNLP Industry 2026** · Paper

FLINT 面向复杂金融数据库中业务概念以不透明整数键存储、简单查询也需要多表关联的问题。系统用查找智能体将财务概念映射为参考表中的实际键值，检索专家编写的相似 SQL 模板，并沿外键链筛选相关表列，而非仅依赖名称相似度。作者用同一金融数据库上的两个数据集评测该系统，共涉及 359 个问题。

[![From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data · 图 1](../../assets/papers/P20_fig1.png)](https://aclanthology.org/2026.emnlp-industry.42.pdf#page=3)

> **读图**　图 1 的两路检索分别查相似查询与参考表，随后汇合到 SQL 生成。执行报错才会沿虚线回到修订环节。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-industry.42/) · 主主题 · [实体与取值匹配](#value-linking) · [上下文工程与知识检索](#context-engineering) · [数据库结构匹配](#schema-linking)

---

<a id="item-p87"></a>

**[DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning](../papers.md#p87)**

**SIGMOD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p87) · Paper

用户说的业务术语可能与数据库中的字段名或编码不同。DIVER 把问题拆成子句，逐轮调用工具查询表结构和实际取值，把推测与查到的事实分开记录。它将核实后的字段、取值和计算规则整理成长短两种提示，供下游模型生成 SQL。作者在 BIRD 等数据集上比较了不同提示和模型的执行准确率。

[![DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning · 图 5](../../assets/papers/P87_fig5.png)](https://arxiv.org/pdf/2602.12064#page=4)

> **读图**　图 5　问题先拆成子句，查找助手依据工具反馈决定下一次探查。证据助手汇总已核实的事实，生成适配下游模型的提示。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3786640) · 主主题 · [实体与取值匹配](#value-linking) · [数据库结构匹配](#schema-linking) · [上下文工程与知识检索](#context-engineering)

---

<a id="item-b11"></a>

**[VLD-Bench](../benchmarks.md#b11)**

评测 · [提出论文 · PACMMOD (SIGMOD) 2026](../papers.md#p19) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p19)

VLD-Bench 在 BIRD 和 Spider 的问句中引入拼写错误、改述等 18 类取值差异，共生成 2,020 题。系统可检索数据库索引，返回候选值。评测统计候选值的精确率，每题找齐参考 SQL 所需的全部值才算完全召回。端到端测试按生成 SQL 与参考 SQL 执行结果一致的比例计分，适合比较同一系统在改写前后的表现。

[![](../../assets/icons/github.svg) 评测来源](https://github.com/athenarc/experimental-analysis-of-value-linking) · 主主题 · [实体与取值匹配](#value-linking)

---

<a id="item-p08"></a>

**[Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](../papers.md#p08)**

**NeurIPS 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p08) · Paper

BIRD 用真实数据库中的问题检验模型能否生成结果正确、执行高效的 SQL。题目要求模型处理带单位或格式不一致的字段值，并利用随题提供的领域知识。作者分别比较查询结果和执行耗时，用两项指标衡量模型在大型数据库上的表现。

[![Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs · 图 2](../../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

> **读图**　图 2 将提问与编写 SQL 分给不同的标注者。两组人都要先通过各自的培训考核，才进入正式标注。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/AlibabaResearch/DAMO-ConvAI/tree/main/bird) · 关联 · [实体与取值匹配](#value-linking) · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p28"></a>

**[SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes](../papers.md#p28)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p28) · Paper

仅看表结构，模型很难判断问题中的名称对应哪一列、库里如何拼写。SDE-SQL 先执行辅助 SQL，分别试查目标列和单个条件，再检查多条件组合，依据返回数据生成查询。若查询能执行却返回空集，模型会拆开子查询定位问题，再试查替代条件并修订 SQL。

[![SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes · 图 1](../../assets/papers/P28_fig1.png)](https://aclanthology.org/2026.acl-long.116.pdf#page=2)

> **读图**　图 1 的两轮辅助查询先核实单项条件，再检查组合条件。执行状态决定接下来要修复报错还是排查空结果。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.116/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Lancelot-Xie/SDE-SQL) · 关联 · [实体与取值匹配](#value-linking)

---

<a id="item-p34"></a>

**[PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents](../papers.md#p34)**

**Findings of ACL 2026** · Paper

PV-SQL 处理两类常见错误，一类是误解数据库中的取值，另一类是生成 SQL 时遗漏问题中的要求。智能体先试查少量记录，确认名称缩写、字段含义等信息，再结合规则提取的约束生成 SQL。验证器检查语法、执行结果和对应的 SQL 结构，把报错或遗漏的约束交给模型逐轮修订。

[![PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents · 图 2](../../assets/papers/P34_fig2.png)](https://aclanthology.org/2026.findings-acl.1286.pdf#page=5)

> **读图**　图 2 的试查已确认加州缩写和延迟发货的定义，验证器仍发现年份条件缺失。查准字段值与覆盖全部要求是两项独立检查。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-acl.1286/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/magic-YuanTian/PV-SQL) · 关联 · [实体与取值匹配](#value-linking)

---

<a id="item-p94"></a>

**[DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework](../papers.md#p94)**

**SIGMOD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p94) · Paper

DeepEye-SQL 先根据问题筛选表、连接路径和取值，再用不同策略生成多条 SQL。系统逐项检查语法、逻辑和结果质量，将错误反馈给生成器修订。最后按执行结果分组，低置信度时再比较候选之间的分歧。作者在 BIRD 和 Spider 上分析了各模块的作用及仍未解决的错误。

[![DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework · 图 3](../../assets/papers/P94_fig3.png)](https://arxiv.org/pdf/2510.17586#page=5)

> **读图**　图 3　四个区域依次展示语义匹配、多路生成、工具检查和选择。检查失败的查询进入修订循环，执行结果的分组影响最终裁决。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3802035) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DeepEye-SQL) · 关联 · [实体与取值匹配](#value-linking)

---

<a id="item-b04"></a>

**[BIRD](../benchmarks.md#b04)**

评测 · [提出论文 · NeurIPS 2023](../papers.md#p08) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p08)

BIRD 要求模型根据单轮自然语言问题和数据库结构生成可执行的 SQL。模型需处理格式不统一的字段值，原论文分别测试提供和不提供外部知识提示的情形。执行准确率（EX）统计预测查询与参考查询在给定数据库上结果集相同的题目比例。原版 VES 仅对结果正确的查询按相对耗时计分，官网后续测试改用 R-VES。

[![BIRD · 核心图](../../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

[![](../../assets/icons/file.svg) 评测来源](https://bird-bench.github.io/) · 关联 · [实体与取值匹配](#value-linking)

**同页相关资料**

- [RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers](#item-p05) · ACL 2020 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p05)
- [CHESS: Contextual Harnessing for Efficient SQL Synthesis](#item-p55) · arXiv 2024
- [APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL](#item-p76) · KDD 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p76)
- [CodeS: Towards Building Open-source Language Models for Text-to-SQL](#item-p96) · SIGMOD 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p96)
- [Curate an effective Genie Agent](#item-i02) · Databricks
- [Conversational Analytics in Looker overview](#item-i04) · Google Cloud
- [XiYan-SQL](#item-o03)
- [LlamaIndex · SQL 检索与联合查询](#item-o09)

[↑ 返回主题导航](#top)

<a id="context-engineering"></a>

## 上下文工程与知识检索 · Context Engineering & Knowledge Retrieval

如何筛选和组织元数据、业务文档与历史查询，给模型提供必要的上下文？

<a id="item-p10"></a>

**[Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation](../papers.md#p10)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p10) · Paper

作者在相同数据集上比较了表结构怎样写进提示、怎样挑选示例，以及示例长度与执行准确率的关系。基于这些实验，DAIL-SQL 用建表语句描述目标数据库，结合问题相似度和预测 SQL 的结构挑选示例。示例只保留问题和 SQL，以减少提示长度。

[![Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation · 图 7](../../assets/papers/P10_fig7.png)](https://arxiv.org/pdf/2308.15363#page=12)

> **读图**　图 7 的横轴是平均提示长度，纵轴是执行准确率。同一面板内，越靠左上方的配置用越短的提示取得越高的准确率。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3641204.3641221) · 主主题 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p17"></a>

**[DCG-SQL: Enhancing In-Context Learning for Text-to-SQL with Deep Contextual Schema Link Graph](../papers.md#p17)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p17) · Paper

DCG-SQL 用当前问题和数据库的表列关系来挑选提示示例。模型先筛选相关表列，再把问题词与表列之间的联系表示为图。图编码器从样例库检索结构相近的示例，语言模型结合示例、用户问题和目标库结构生成 SQL。

[![DCG-SQL: Enhancing In-Context Learning for Text-to-SQL with Deep Contextual Schema Link Graph · 图 1](../../assets/papers/P17_fig1.png)](https://aclanthology.org/2025.acl-long.748.pdf#page=3)

> **读图**　图 1 先删去无关表列，再把词语与保留字段之间的联系编码成图。检索器用这张图找示例，生成器据此写查询。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.748/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/jjklle/DCG-SQL) · 主主题 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p21"></a>

**[ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases](../papers.md#p21)**

**ACL System Demonstrations 2025** · Paper

ADEPT-SQL 面向企业数据库中的专业术语、复杂表结构和模型计算成本问题。系统依次进行领域术语扩展、相关表列匹配和历史查询检索，再将表结构提示、术语消歧和相似 SQL 示例组合起来，引导较小的开源模型生成查询。作者在石油工程领域的真实数据库上评测执行准确率。

[![ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases · 图 1](../../assets/papers/P21_fig1.png)](https://aclanthology.org/2025.acl-demo.27.pdf#page=2)

> **读图**　图 1 中，示例检索是否命中决定后续提示的内容。命中时带入历史问答，未命中时采用有针对性的零样本提示。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-demo.27/) · 主主题 · [上下文工程与知识检索](#context-engineering) · [数据库结构匹配](#schema-linking)

---

<a id="item-p22"></a>

**[Text-to-SQL for Enterprise Data Analytics](../papers.md#p22)**

**AAE Workshop @ KDD 2025** · Paper

LinkedIn 将库表元数据、历史查询、内部文档和代码组织成知识图谱，并通过聚类为不同团队和业务域确定相关数据表。查询智能体从图谱检索并排序上下文，生成 SQL，自动修正不存在的引用和语法错误；对话界面同时支持数据发现、查询编写和调试。作者通过内部评测及消融实验分析各组件的贡献。

[![Text-to-SQL for Enterprise Data Analytics · 图 2](../../assets/papers/P22_fig2.png)](https://arxiv.org/pdf/2507.14372#page=3)

> **读图**　图 2 中的修复路径取决于错误类型。发现不存在的表或列时，研究智能体会重新查询图谱，补充有效的结构信息。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2507.14372) · 主主题 · [上下文工程与知识检索](#context-engineering) · [知识图谱与本体](#ontology)

---

<a id="item-p23"></a>

**[EntSQL: A Benchmark for Grounding Text-to-SQL in Long-Context Enterprise Knowledge](../papers.md#p23)**

**arXiv 2026** · Paper

企业里的指标口径、报表规则和业务术语常写在内部文档中。EntSQL 把来自五个业务领域的问题、数据库、参考 SQL 和业务说明配成中英对齐样例，要求模型从长文档中找到适用规则，再写出查询。作者用执行结果比较模型在不同知识输入条件下的表现。

[![EntSQL: A Benchmark for Grounding Text-to-SQL in Long-Context Enterprise Knowledge · 图 1](../../assets/papers/P23_fig1.png)](https://arxiv.org/pdf/2606.03363#page=3)

> **读图**　图 1 从业务问题出发，将专家编写的 SQL 与证据、文档配对。后续翻译和交叉复核让中英文版本指向同一项业务要求。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.03363) · 主主题 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p127"></a>

**[KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers](../papers.md#p127)**

**ACL 2021** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p127) · Paper

KaggleDBQA 从八个真实数据库收集问题，保留缩写列名和领域编码，让提问者看列说明和样本行，避免直接照抄原列名。研究者将列说明拼到列名后，重新计算问题与列的匹配关系，再用其他数据库做领域适配，用少量目标库样例微调。实验在同一测试集上分别比较这些步骤，检查模型能否选对字段并补齐隐含条件。

[![KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers · 图 1](../../assets/papers/P127_fig1.png)](https://aclanthology.org/2021.acl-long.176.pdf#page=2)

> **读图**　图 1　要找出威斯康星州获得联邦拨款最多的学区，先按州代码连接两张表，再用列说明将拨款总额对应到 t_fed_rev，降序排列并取第一行。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2021.acl-long.176/) · 主主题 · [上下文工程与知识检索](#context-engineering) · [数据库结构匹配](#schema-linking)

---

<a id="item-i01"></a>

**[Cortex Analyst Verified Query Repository](../reports.md#i01)**

报告 · Snowflake

Snowflake Cortex Analyst 将用户问题和经核验的 SQL 成对保存在语义模型的 verified_queries 中。SQL 必须引用模型定义的逻辑表和列，以便沿用模型中的指标口径。维护者检查查询及结果，修正并重跑后再保存。遇到相似问题时，系统参考库中示例生成 SQL，调用方可从 API 响应的 confidence 字段追溯所用示例。

[![](../../assets/icons/file.svg) 报告原文](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository) · 主主题 · [上下文工程与知识检索](#context-engineering) · [业务语义与语义层](#semantic-layer)

---

<a id="item-i02"></a>

**[Curate an effective Genie Agent](../reports.md#i02)**

报告 · Databricks

Databricks 建议从少量表和常见业务问题入手配置 Genie Agent。用列描述和同义词帮助 Genie 选列，用知识库中的 SQL 表达式统一指标和筛选口径，再用完整查询示范复杂问法。对于销售分析缺少时间范围等情况，用文字规定何时追问。配置者检查生成的 SQL，将审核过的问题及不同问法用于回归测试。

[![](../../assets/icons/file.svg) 报告原文](https://docs.databricks.com/aws/en/genie-agents/best-practices) · 主主题 · [上下文工程与知识检索](#context-engineering) · [业务语义与语义层](#semantic-layer) · [实体与取值匹配](#value-linking)

---

<a id="item-i03"></a>

**[Conversational analytics overview](../reports.md#i03)**

报告 · Google Cloud

BigQuery 建议先把关联表连接成视图，减少智能体猜错连接条件的机会。配置业务上下文时，优先提供已验证查询，让匹配的问题直接执行预设 SQL，再用术语表把业务概念对应到具体列，用自然语言指令规定财务日历等通用规则。若多个团队对同一指标的定义有分歧，可拆分智能体，避免指令冲突。

[![](../../assets/icons/file.svg) 报告原文](https://docs.cloud.google.com/bigquery/docs/conversational-analytics) · 主主题 · [上下文工程与知识检索](#context-engineering) · [业务语义与语义层](#semantic-layer)

---

<a id="item-i08"></a>

**[Best Practices for SQL Generation with Select AI](../reports.md#i08)**

报告 · Oracle

Oracle Select AI 指南区分了两类多表查询问题。模型看不到表间关系时，可在 AI 配置中开启主外键元数据。若模型仍反复选错连接条件，可从 V$SQL 找出常用连接，按业务规则写入视图，并把常用指标公式定义为视图列。大型数据库还可按问题检索相关对象，给用户提问和模型回复留出上下文空间。

[![](../../assets/icons/file.svg) 报告原文](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html) · 主主题 · [上下文工程与知识检索](#context-engineering) · [业务语义与语义层](#semantic-layer)

---

<a id="item-i22"></a>

**[Introducing DataHub Analytics Agent](../reports.md#i22)**

报告 · DataHub

为减少 SQL 能执行却用错收入口径或查到过期数据的情况，DataHub Analytics Agent 在生成 SQL 前通过 MCP 和 Agent Context Kit 查询企业目录，按术语表解释指标，优先选取文档齐全、负责人活跃的表，并在数据过期时提示用户。对话中遇到未定义的术语或缺失的表说明时，智能体向目录提交草案，供数据团队审核。

[![](../../assets/icons/file.svg) 报告原文](https://datahub.com/blog/datahub-analytics-agent/) · 主主题 · [上下文工程与知识检索](#context-engineering) · [数据发现与数据源定位](#data-discovery)

---

<a id="item-i23"></a>

**[How to Build Your In-House Analytics Agent Fully with Open Source](../reports.md#i23)**

报告 · nao

nao 的自建分析智能体指南建议从一个高频业务问题和 5 至 10 张表起步，整理表结构、样本行、dbt 模型、关联规则和指标口径。团队把真实问题和参考 SQL 配成测试用例，每次改动上下文后重跑，比较各类问题的准确率、耗时和成本。若移除规则文件后表现更好，就清理或重写规则。上线后再把失败对话补入测试集。

[![](../../assets/icons/file.svg) 报告原文](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/) · 主主题 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-o21"></a>

**[DataHub Analytics Agent](../projects.md#o21)**

项目

DataHub Analytics Agent 将自然语言问题转成 SQL，交给数据仓库执行，再根据结果生成图表。接入可选的 DataHub 目录后，智能体可检索指标定义，核对文档推荐的表与实际字段。若用户在对话中纠正了口径，智能体还可据此提议修订文档，经用户确认后写回目录，供后续查询检索。

[![DataHub Analytics Agent · 核心图](../../assets/projects/O21.png)](https://raw.githubusercontent.com/datahub-project/analytics-agent/90e34d49742852cd70b8ec506ba0ffaa1fe1bf90/docs/analytics-agent.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/datahub-project/analytics-agent) · 主主题 · [上下文工程与知识检索](#context-engineering) · [数据发现与数据源定位](#data-discovery)

---

<a id="item-b12"></a>

**[EntSQL](../benchmarks.md#b12)**

评测 · [提出论文 · arXiv 2026](../papers.md#p23)

EntSQL 覆盖五个企业业务领域。模型根据中文或英文问题、数据库结构和企业长文档，找出适用的业务规则，生成 SQL，在提供的 SQLite 库上执行并提交 CSV 结果。论文按每题一条最终查询计算执行准确率，结果经规范化后与参考查询结果一致即判对，未指定排序时忽略行序。公开数据集未附标准答案，本地脚本可检查提交格式。

[![EntSQL · 核心图](../../assets/papers/P23_fig1.png)](https://arxiv.org/pdf/2606.03363#page=3)

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/XuWave/Rethinking_Enterprise_Text_to_SQL) · 主主题 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p13"></a>

**[Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](../papers.md#p13)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p13) · Paper

Spider 2.0 让模型在真实项目环境中完成企业数据库任务。模型需要查阅库表元数据、SQL 方言文档和项目代码，执行一条或多条查询，并根据运行结果修改代码。作者用 632 个任务评测了这一过程。

[![Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows · 图 1](../../assets/papers/P13_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/46c10f6c8ea5aa6f267bcdabcb123f97-Paper-Conference.pdf#page=2)

> **读图**　图 1 把方言文档和项目代码放在查询环境里。模型可在执行过程中继续查阅这些材料，修正下一条语句。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p33"></a>

**[When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL](../papers.md#p33)**

**EMNLP 2026** · Paper

交互式查询中的业务阈值、字段含义和用户意图散落在不同来源，过早提交 SQL 会把有限的交互预算花在反复试错上。PASCAL 根据缺失信息的需求程度和获取成本，先提供数据库结构、检索知识库，再向用户确认剩余歧义。重复报错会触发换源或追问，后续问题可复用上一阶段的证据和成功查询。

[![When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL · 图 2](../../assets/papers/P33_fig2.png)](https://aclanthology.org/2026.emnlp-main.465.pdf#page=4)

> **读图**　图 2 中，控制器既决定下一步从哪里取证，也保留成功的查询。用户追问时，已有查询可成为新一轮的起点。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.465/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/authurlord/PASCAL_Release) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p61"></a>

**[Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL](../papers.md#p61)**

**arXiv 2026** · Paper

检索漏表时，模型仍可能写出未展示的表名或使用未提供的标识符，得到与参考查询一致的结果。GEX 在执行匹配的基础上检查表名来源、标识符重映射后的结果和自然键常量的依据。作者固定检索到的表，在改名和重映射后的数据库副本上重新生成查询，比较哪种分数更能预测迁移表现。

[![Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL · 图 1](../../assets/papers/P61_fig1.png)](https://arxiv.org/pdf/2612.11688#page=7)

> **读图**　图 1 固定一次检索结果，再分别在原库和重映射副本上生成查询。两次表现的差异有助于判断模型是否依赖记住的标识符。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.11688) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p105"></a>

**[Automatic Database Configuration Debugging using Retrieval-Augmented Language Models](../papers.md#p105)**

**SIGMOD 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p105) · Paper

Andromeda 面向数据库配置故障诊断。系统离线索引历史问题和数据库手册，在线根据用户描述检索相关材料，结合目标数据库的异常运行指标，推断可能需要调整的参数及取值。作者分别考察推荐参数与参考答案的重合程度，以及应用配置后实际解决问题的比例。

[![Automatic Database Configuration Debugging using Retrieval-Augmented Language Models · 图 3](../../assets/papers/P105_fig3.png)](https://arxiv.org/pdf/2412.07548#page=4)

> **读图**　图 3　下半部分将历史问答和手册编码入库。上半部分汇合文档检索和运行指标分析结果，由推理模块给出配置建议。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709663) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/Andromeda) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p107"></a>

**[SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence](../papers.md#p107)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p107) · Paper

用户连续问数时，常省略上一轮的筛选条件或使用含义不明确的业务术语。SiriusBI 从对话中补齐条件，检索业务知识并按需追问，再根据领域和标注数据选择直接生成 SQL 或先构造语义表示。分析模块根据查询结果拆分任务，调用统计和预测工具生成报告。

[![SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence · 图 2](../../assets/papers/P107_fig2.png)](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf#page=3)

> **读图**　图 2　上方从对话补全走向意图澄清，中间的知识库为选表和查询提供业务定义。下方将 SQL 结果交给数据准备与分析工具。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TencentBigData-SiriusAI/SiriusBI) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p119"></a>

**[QUEST: Query Optimization in Unstructured Document Analysis](../papers.md#p119)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p119) · Paper

在法律文书等文本上执行查询时，同一属性在不同文档中的抽取成本可能差异很大。QUEST 先用文档摘要筛选来源，再从样本文档中找到包含目标属性的片段，用这些示例检索其他文档中的证据。执行时，系统逐篇估计抽取成本，结合条件通过率安排过滤顺序，并把连接条件转为可提前执行的过滤操作，减少无效抽取。

[![QUEST: Query Optimization in Unstructured Document Analysis · 图 1](../../assets/papers/P119_fig1.png)](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf#page=4)

> **读图**　图 1　上层展示文档与片段两级索引，中层从样本文档提取属性证据以检索相关片段。下层展示如何逐篇调整过滤顺序，以及将连接转化为过滤的过程。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/qiyandeng/QUEST) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-p126"></a>

**[GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization](../papers.md#p126)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p126) · Paper

数据库有数百个配置参数，逐次运行工作负载寻找合适的取值组合代价高。GPTuner 用语言模型从手册和网页提取推荐值、上下界与特殊取值，再按目标负载筛选参数。优化器先在少量候选值上试运行，再沿用已经学到的性能模型，在更细的范围内搜索，以实际吞吐量或延迟选择配置。

[![GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization · 图 3](../../assets/papers/P126_fig3.png)](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf#page=5)

> **读图**　图 3　上方将手册和网页中的参数建议整理为结构化记录，右侧按负载筛选参数并限定取值范围。左下方的优化器先粗搜再细搜，把实测表现最好的参数组合返回给用户。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/SolidLao/GPTuner) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-i05"></a>

**[Add and configure data sources in Fabric data agent](../reports.md#i05)**

报告 · Microsoft

Microsoft Fabric Data Agent 最多可组合五个数据源。指南按六类来源说明如何选源、限定查询范围和配置示例。SQL 服务按向量相似度检索问句与 SQL 示例，辅助生成 T-SQL。Power BI 语义模型的预览配置则允许在问题匹配时直接运行预写的 DAX。使用本体时，智能体依据实体绑定定位底层来源，由该来源按提问者权限执行查询。

[![](../../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) · 关联 · [上下文工程与知识检索](#context-engineering) · [知识图谱与本体](#ontology)

---

<a id="item-i11"></a>

**[Inside OpenAI’s in-house data agent](../reports.md#i11)**

报告 · OpenAI

相似数据表可能只在流量范围上有差别，单看字段和历史查询很难选对。OpenAI 的内部数据智能体用 Codex 追溯建表代码，每天将提取的口径、表使用记录和专家注释合并建索引。分析时按需检索，遇到意外空结果就检查连接和筛选条件，修正后重试。团队用人工编写的参考 SQL 及其执行结果持续检查回归。

[![Inside OpenAI’s in-house data agent · 核心图](../../assets/reports/I11.png)](https://images.ctfassets.net/kftzwdyauwt9/1ZQ17A7DpqoQwM5FY5mPQb/db3ec91b07b5c4760d212fb918df53f7/oai_in-house_data_agent_How_it_works_desktop-light.svg?w=1800&fm=png)

[![](../../assets/icons/file.svg) 报告原文](https://openai.com/index/inside-our-in-house-data-agent/) · [中文原文](https://openai.com/zh-Hans-CN/index/inside-our-in-house-data-agent/) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-i12"></a>

**[Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions](../reports.md#i12)**

报告 · Anthropic

Slack 用户往往只看到一两个数字，难以察觉指标口径已变。Anthropic 让 Claude Tag 每次会话重读数据仓库项目中的技能文件，按团队约定做漏斗分析或预测，并检索同期故障记录解释指标波动。团队限制共享服务账号可读的表和列，按业务域跟踪经语义层查询的比例，借此发现过时的技能或尚未覆盖的问题。

[![Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions · 核心图](../../assets/reports/I12.png)](https://assets.claude.com/6b2efdbb4fb54c3220f5c57ab7db76ec0e2fdf38.png)

[![](../../assets/icons/file.svg) 报告原文](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-i15"></a>

**[Inside Vera, DoorDash’s Data Agent](../reports.md#i15)**

报告 · DoorDash · 2026-09-16

DoorDash 的数据源分散，同一指标在不同业务线可能有不同口径。Vera 并行检索业务人员编写的指标说明和已建模的表、字段与关联关系，将查询限制在已验证的数据源内。团队从日常讨论和工单中提炼评测题，由业务负责人审核，用这些题决定新知识何时可以启用，并检查系统是否选对表、答对问题。

[![Inside Vera, DoorDash’s Data Agent · 核心图](../../assets/reports/I15.png)](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)

[![](../../assets/icons/file.svg) 报告原文](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/) · 关联 · [上下文工程与知识检索](#context-engineering) · [业务语义与语义层](#semantic-layer)

---

<a id="item-o04"></a>

**[Dataherald](../projects.md#o04)**

项目

Dataherald 提供面向关系数据库的自然语言转 SQL 接口。引擎按数据库连接检索相似问题及其示例 SQL，并取回管理员指令。选表工具按问题与表描述的向量相似度筛选候选表，再调整示例 SQL 引用表的相关性分数。智能体可查看表结构、核对字段取值，并根据试执行报错修改查询。

[![Dataherald · 核心图](../../assets/projects/O04.png)](https://raw.githubusercontent.com/Dataherald/dataherald/f8946182e6db55522b88cd5a831c788339b8fc42/services/engine/docs/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Dataherald/dataherald) · 关联 · [上下文工程与知识检索](#context-engineering) · [数据库结构匹配](#schema-linking)

---

<a id="item-o05"></a>

**[Vanna（原仓库已归档）](../projects.md#o05)**

项目

Vanna 2.0 让应用沿用已有登录身份提供自然语言查数。工具注册表按用户组筛选模型可见的工具，执行前再核验权限。模型生成 SQL 后，查询工具把非空 SELECT 结果制成表格，另存 CSV 供绘图工具读取，只将预览和文件名交给模型。工具授权与行级过滤需分开处理，随附的 SQLite 执行器直接执行传入的 SQL。

[![Vanna（原仓库已归档） · 核心图](../../assets/projects/O05.png)](https://raw.githubusercontent.com/vanna-ai/vanna/365d0617c1a4567ffee1b19b40c27feb4206bfcf/img/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/vanna-ai/vanna) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-o20"></a>

**[nao](../projects.md#o20)**

项目

nao 让数据团队把数仓元数据、dbt 项目和业务规则整理成分析智能体可读的文件。用户在对话中提问，智能体可调用数仓查询，再用本地 DuckDB 联查已有结果与文件，并将分析做成可分享的交互式报表。团队修改上下文后，可用预设问题重跑测试，将实际结果与参考 SQL 的查询结果比对。

[![nao · 核心图](../../assets/projects/O20.png)](https://raw.githubusercontent.com/getnao/nao/212d8d477bb36e0785f961c9aea0debe3dadbb83/.github/images/nao_UI.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/getnao/nao) · 关联 · [上下文工程与知识检索](#context-engineering)

---

<a id="item-o23"></a>

**[SQLBot](../projects.md#o23)**

项目

SQLBot 将对话中的追问补全为本轮分析意图，用提取的业务词及同义词匹配数据表，再用完整意图检索相似问法及对应的 SQL 示例。模型结合表结构、术语和示例生成 SQL。后端从语句中解析实际引用的表，在启用清单检查时核对访问范围，再按请求返回 SQL、查询结果或图表。

[![SQLBot · 核心图](../../assets/projects/O23.png)](https://github.com/user-attachments/assets/8bc40db1-2602-4b68-9802-b9be36281967)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/dataease/SQLBot) · 关联 · [上下文工程与知识检索](#context-engineering) · [数据库结构匹配](#schema-linking)

**同页相关资料**

- [Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](#item-p08) · NeurIPS 2023 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p08)
- [From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data](#item-p20) · EMNLP Industry 2026
- [Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge](#item-p24) · Findings of EMNLP 2026
- [CHESS: Contextual Harnessing for Efficient SQL Synthesis](#item-p55) · arXiv 2024
- [DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning](#item-p87) · SIGMOD 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p87)
- [QueryGPT – Natural Language to SQL Using Generative AI](#item-i24) · Uber
- [WrenAI](#item-o02)
- [Datus Agent](#item-o19)
- [BIRD-Ent](#item-b09)

[↑ 返回主题导航](#top)

<a id="semantic-layer"></a>

## 业务语义与语义层 · Business Semantics & Semantic Layers

如何统一定义指标、维度、关联关系与计算口径？

<a id="item-i04"></a>

**[Conversational Analytics in Looker overview](../reports.md#i04)**

报告 · Google Cloud

Looker 对话分析让 Gemini 根据 LookML 字段定义和智能体指令，把业务用语映射到维度与度量。遇到“NY”这类可能指城市或州的取值，智能体可抽样检查字段或向用户追问。智能体选定字段、筛选条件、排序和返回条数后，Looker 按模型中的关联、聚合和权限规则生成并执行查询，再由 Gemini 解读结果。

[![](../../assets/icons/file.svg) 报告原文](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview) · 主主题 · [业务语义与语义层](#semantic-layer) · [数据库结构匹配](#schema-linking) · [实体与取值匹配](#value-linking)

---

<a id="item-o02"></a>

**[WrenAI](../projects.md#o02)**

项目

WrenAI 为已有智能体提供可共享的业务语义和查询引擎。团队用 MDL 定义模型、指标和表间关系，智能体检索相关定义与已确认的查询示例，针对逻辑模型编写 SQL。WrenAI 的 Rust 引擎展开模型和计算字段，规划器把展开结果写入公用表表达式（CTE），转换成目标数据库的 SQL 方言，再由连接器提交执行。

[![WrenAI · 核心图](../../assets/projects/O02.png)](https://raw.githubusercontent.com/Canner/WrenAI/2d0a3b0eca3ee5c4a1e75a21ebf5cb6575496112/misc/wren-ai-architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Canner/WrenAI) · 主主题 · [业务语义与语义层](#semantic-layer) · [上下文工程与知识检索](#context-engineering)

---

<a id="item-o12"></a>

**[Cube](../projects.md#o12)**

项目

Cube Core 将指标、维度、表间关联和访问规则写入共享语义模型，BI 工具、应用和智能体可通过 SQL、REST 或 GraphQL 复用同一套业务定义。处理 REST 查询时，编译器根据度量能否累加、维度是否齐全和时间粒度是否兼容，判断能否从预聚合表计算结果，再生成 SQL 和参数交给执行层。

[![Cube · 核心图](../../assets/projects/O12.png)](https://raw.githubusercontent.com/cube-js/cube/f792d845370a8d629d4065db44fc01d59e5433ef/.github/assets/cube-core-schema.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/cube-js/cube) · 主主题 · [业务语义与语义层](#semantic-layer)

---

<a id="item-o35"></a>

**[Semantic Model Generator](../projects.md#o35)**

项目

Semantic Model Generator 从 Snowflake 表和视图生成供 Cortex Analyst 使用的 YAML 语义模型草稿。程序按列类型划分维度、时间维度和度量，缺少注释时调用 Cortex 起草说明。用户再补充利润公式等业务定义。该版 README 注明，Snowsight 原生语义视图生成器已取代这款 Streamlit 应用。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Snowflake-Labs/semantic-model-generator) · 主主题 · [业务语义与语义层](#semantic-layer)

---

<a id="item-p53"></a>

**[A Semantic-Layer-Mediated Agent for Natural Language to SQL over Heterogeneous Enterprise Databases](../papers.md#p53)**

**arXiv 2026** · Paper

QUVI 面向物理表众多、字段含义不透明且 SQL 方言不同的企业数据库，将业务意图与物理执行分离。智能体先在人工维护的语义层上构造语义模型查询（SMQ），由确定性引擎编译为目标方言的 SQL；再检查、组合这些 SQL 并补写复杂分析逻辑，交给目标数据库执行。系统支持 SQLite、BigQuery 和 Snowflake 等后端。

[![A Semantic-Layer-Mediated Agent for Natural Language to SQL over Heterogeneous Enterprise Databases · 图 1](../../assets/papers/P53_fig1.png)](https://arxiv.org/pdf/2606.31041#page=2)

> **读图**　图 1 将语义层编译、查询路由和结果提交分开。编译器提供 SQL 片段，智能体还需补全最终查询，执行后再提交结果。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.31041) · 关联 · [业务语义与语义层](#semantic-layer)

---

<a id="item-p59"></a>

**[Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](../papers.md#p59)**

**arXiv 2026** · Paper

字节跳动以版本化领域知识定义证据、计划和结果三类契约，分别检查诊断依据是否充分、分析计划是否合法以及任务是否真正完成。系统按检查结果补取证据或修订计划，必要时由人授权操作；分析任务中，模型使用 Pacta 领域语言表达计划，编译器依据受信任的指标、维度和统计粒度定义确定性生成 SQL，最终以结果条件判断任务是否完成。

[![Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes · 图 1](../../assets/papers/P59_fig1.png)](https://arxiv.org/pdf/2612.10222#page=5)

> **读图**　图 1 中的检查状态决定下一步是补充证据、修改计划还是结束。虚线回路标出了允许重试的位置。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.10222) · 关联 · [业务语义与语义层](#semantic-layer)

---

<a id="item-p63"></a>

**[What Does Tool Ablation Measure? A Text-to-SQL Agent Study](../papers.md#p63)**

**arXiv 2026** · Paper

工具消融可能同时移除工具的执行能力和它提供的信息渠道，因而无法区分二者的贡献。作者以语义层 SQL 翻译器为例，引入只返回物理字段映射、不执行翻译的只读替代工具，并与保留或移除翻译器的条件对比。实验表明，执行功能与信息获取的贡献可能方向相反，直接消融可能掩盖这一差异。

[![What Does Tool Ablation Measure? A Text-to-SQL Agent Study · 图 2](../../assets/papers/P63_fig2.png)](https://arxiv.org/pdf/2611.41327#page=7)

> **读图**　图 2 加入只返回映射的对照组。将它分别与完整工具和移除工具的情形比较，可以分辨字段信息与翻译功能各自的作用。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.41327) · 关联 · [业务语义与语义层](#semantic-layer)

---

<a id="item-p74"></a>

**[QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report)](../papers.md#p74)**

**arXiv 2026** · Paper

QwenPaw-Data 将企业数据分析拆分为三个协作子系统：DataBridge 以元数据图、知识图和执行轨迹图提供业务语义与证据；Skill-Hub 将专家分析方法封装成可复用、可验证的技能；Host 在可控运行环境中组织执行并保存分析产物。系统将语义、方法、轨迹和反馈持续沉淀回知识资产，支撑后续分析任务，作者在阿里巴巴内部场景及公开评测中验证该架构。

[![QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report) · 图 1](../../assets/papers/P74_fig1.png)](https://arxiv.org/pdf/2607.11019#page=7)

> **读图**　图 1 中，DataBridge 提供证据，Skill-Hub 提供分析方法。Host 负责调度两者，并在流程中断后恢复执行。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2607.11019) · 关联 · [业务语义与语义层](#semantic-layer) · [知识图谱与本体](#ontology)

---

<a id="item-i20"></a>

**[What’s new with Google Data Cloud](../reports.md#i20)**

报告 · Google Cloud

Google Cloud 按周汇总数据产品更新。围绕对话式分析，Knowledge Catalog 把不同平台的指标公式、关联路径和底表组织成上下文图，供智能体查询时复用。团队可将已发布的 BigQuery 智能体配置导出到 Git，用 Cloud Build 跨环境部署。汇总还介绍了用合成数据和参考答案测试智能体、按语义评估 SQL 的方法。

[![](../../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud) · 关联 · [业务语义与语义层](#semantic-layer)

---

<a id="item-i21"></a>

**[Now everyone can put data to work](../reports.md#i21)**

报告 · OpenAI

ChatGPT Work 的 Data agent 让业务人员在对话中追查指标变化。它结合获准连接的数据源和企业文档，借助 dbt、已有 BI 看板等提供的指标定义和数据关系解释结果，查询沿用连接账户的表、行、列权限。用户可追问并查看证据，把分析转成团队能编辑、刷新和共享的交互式看板。

[![](../../assets/icons/file.svg) 报告原文](https://openai.com/index/put-data-to-work/) · 关联 · [业务语义与语义层](#semantic-layer)

---

<a id="item-o01"></a>

**[DB-GPT](../projects.md#o01)**

项目

DB-GPT 让分析人员把指标口径和分析步骤分别保存为已发布的定义和可复用的工作流。生成 SQL 前，智能体可在当前数据源中查找业务术语，按版本读取指标公式与维度。查询工具检查 SQL 是否只读，执行后将结果预览交给模型，并保留 SQL 和结果表供用户复查。工作流可并行安排趋势分析与数据质量检查，再汇总复核数字。

[![DB-GPT · 核心图](../../assets/projects/O01.png)](https://raw.githubusercontent.com/eosphoros-ai/DB-GPT/6b2577eb06beeb22dfbb1b236acb8fa55885b83d/assets/readme-en/workflow.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/eosphoros-ai/DB-GPT) · 关联 · [业务语义与语义层](#semantic-layer)

---

<a id="item-o11"></a>

**[MetricFlow](../projects.md#o11)**

项目

MetricFlow 是配合 dbt 项目使用的指标查询编译库。调用方指定指标、分组维度和时间范围，编译器依据语义模型寻找能提供指标输入的数据源，排除无法关联所需维度的方案，优先选择连接次数少的方案。它把连接、聚合和指标计算组织成数据流计划，优化后生成目标数据库方言的 SQL。

[![MetricFlow · 核心图](../../assets/projects/O11.png)](https://raw.githubusercontent.com/dbt-labs/metricflow/4dd212bdeac462b70c968410666d0f3ffc815ce8/assets/example_plan.svg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/dbt-labs/metricflow) · 关联 · [业务语义与语义层](#semantic-layer)

---

<a id="item-o19"></a>

**[Datus Agent](../projects.md#o19)**

项目

Datus Agent 把表结构、参考 SQL、指标定义和业务规则组织成可检索的知识库，供不同业务域的子智能体生成 SQL、查询指标和制作报表。其中 AskMetrics 优先沿主题树匹配已有指标，核对计算公式与字段含义后选定分组和时间粒度，由 Dosi 编译并执行查询。若现有指标无法回答问题，默认会说明缺口，不自行编写 SQL 补算。

[![Datus Agent · 核心图](../../assets/projects/O19.png)](https://raw.githubusercontent.com/Datus-ai/Datus-agent/b3cfce5dff4d9f97872262e6c2b6b142c80680ad/docs/assets/datus_architecture.svg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Datus-ai/Datus-agent) · 关联 · [业务语义与语义层](#semantic-layer) · [上下文工程与知识检索](#context-engineering)

---

<a id="item-o24"></a>

**[Lightdash](../projects.md#o24)**

项目

Lightdash 让仪表盘和分析智能体共用 dbt 或 Lightdash YAML 中定义的指标、维度和表连接。智能体选定字段和筛选条件后，查询工具先核对模型，后端再根据所选字段和强制筛选条件确定要连接的表，生成 SQL。核心 BI 可开源自托管，云版提供智能体，自托管实例在生产环境使用该智能体工具需企业订阅。

[![Lightdash · 核心图](../../assets/projects/O24.png)](https://raw.githubusercontent.com/lightdash/lightdash/9aa6abcb2972cc00f21cc0bd9209a80723a0b5a1/static/screenshots/lightdash_preview.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/lightdash/lightdash) · 关联 · [业务语义与语义层](#semantic-layer)

**同页相关资料**

- [Cortex Analyst Verified Query Repository](#item-i01) · Snowflake
- [Curate an effective Genie Agent](#item-i02) · Databricks
- [Conversational analytics overview](#item-i03) · Google Cloud
- [Best Practices for SQL Generation with Select AI](#item-i08) · Oracle
- [Inside Vera, DoorDash’s Data Agent](#item-i15) · DoorDash

[↑ 返回主题导航](#top)

<a id="ontology"></a>

## 知识图谱与本体 · Knowledge Graphs & Ontologies

如何表达业务实体及其关系，并映射到底层数据？

<a id="item-p117"></a>

**[Agent-OM: Leveraging LLM Agents for Ontology Matching](../papers.md#p117)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p117) · Paper

两套本体可能用不同名称或编码表达同一概念。Agent-OM 的检索智能体提取实体名称、词义、关系和元数据，写入关系库与向量库。匹配智能体融合多路检索排名、核验候选，再交换两套本体的角色，保留双向一致的映射。

[![Agent-OM: Leveraging LLM Agents for Ontology Matching · 图 1](../../assets/papers/P117_fig1.png)](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf#page=3)

> **读图**　图 1　上下两个智能体共享关系库与向量库。分别以每套本体为起点执行后，合并工具取两次映射的交集。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/qzc438/ontology-llm) · 主主题 · [知识图谱与本体](#ontology)

---

<a id="item-i06"></a>

**[Use Ontology as context in Fabric data agent](../reports.md#i06)**

报告 · Microsoft

用户按业务术语提问时，Fabric 数据智能体通过只读本体中的实体、同义词和绑定关系定位底层数据源，生成 SQL、KQL 或 DAX，由数据源按提问者权限执行。若查询选错表，可将运行步骤中的查询与下载的本体上下文对照，检查实体映射。共享定义需在本体中修改，刷新后再测试。

[![Use Ontology as context in Fabric data agent · 核心图](../../assets/reports/I06.png)](https://learn.microsoft.com/en-us/fabric/data-science/media/data-agent-ontology-as-context/view-run-steps.png)

[![](../../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources) · 主主题 · [知识图谱与本体](#ontology)

---

<a id="item-i07"></a>

**[AIP Analyst • Capabilities](../reports.md#i07)**

报告 · Palantir

Palantir AIP Analyst 可按名称、别名或描述查找本体中的对象类型，沿关系查找关联对象，形成对象集后执行分组聚合或 SQL 查询。需要分析底层数据时，可按对象类型找到支撑数据集，将查询结果接入后续 SQL。用户能逐项开关工具，智能体也能按类别调整工具，并在问题含糊时追问。

[![AIP Analyst • Capabilities · 核心图](../../assets/reports/I07.png)](https://www.palantir.com/docs/resources/foundry/aip-analyst/aip-analyst-tools.png)

[![](../../assets/icons/file.svg) 报告原文](https://www.palantir.com/docs/foundry/aip-analyst/capabilities) · 主主题 · [知识图谱与本体](#ontology)

---

<a id="item-p51"></a>

**[DataLab: A Unified Platform for LLM-Powered Business Intelligence](../papers.md#p51)**

**ICDE 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p51) · Paper

DataLab 把数据准备、查询、分析和制图放在同一本可编辑的计算笔记本中。平台从历史脚本和数据血缘中提取业务知识，结合企业术语构建知识图谱，供各任务智能体查阅。智能体通过共享缓冲区交换中间结果，按单元格依赖选择上下文，用户可以修改生成的 SQL、Python 代码或图表后继续分析。

[![DataLab: A Unified Platform for LLM-Powered Business Intelligence · 图 1](../../assets/papers/P51_fig1.png)](https://arxiv.org/pdf/2412.02205#page=3)

> **读图**　图 1 上层展示不同智能体操作的笔记本，下层说明领域知识、通信和单元格依赖怎样决定它们能读取哪些上下文。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65448.2025.00326) · 关联 · [知识图谱与本体](#ontology)

**同页相关资料**

- [Text-to-SQL for Enterprise Data Analytics](#item-p22) · AAE Workshop @ KDD 2025
- [QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report)](#item-p74) · arXiv 2026
- [Chorus: Foundation Models for Unified Data Discovery and Exploration](#item-p112) · PVLDB 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p112)
- [Add and configure data sources in Fabric data agent](#item-i05) · Microsoft

[↑ 返回主题导航](#top)
