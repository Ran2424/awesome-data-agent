<a id="top"></a>

# <img src="../../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成与结构化推理 · Query Generation & Reasoning

[返回目录](../../README.md) · 共 124 条 · 主主题 58 条 · 关联 66 条

> **如何把自然语言需求转化为正确、可执行的 SQL、语义查询或计算逻辑？**
>
> 基础生成关注如何写出 SQL，复杂查询关注如何拆分和组合计算，候选搜索关注如何在多个方案中选择。训练数据和优化方法按训练目标归类。

[SQL 生成与约束解码 (71)](#text-to-sql) · [表格理解与推理 (10)](#table-reasoning) · [复杂查询分解与构造 (19)](#complex-sql) · [查询表示、改写与编译 (17)](#query-compilation) · [模型训练与数据构建 (33)](#model-training) · [查询搜索与候选选择 (17)](#candidate-search)

<a id="text-to-sql"></a>

## SQL 生成与约束解码 · SQL Generation & Constrained Decoding

如何从问题生成 SQL，并在生成过程中约束语法和字段引用？

<a id="item-p01"></a>

**[Seq2SQL: Generating Structured Queries from Natural Language Using Reinforcement Learning](../papers.md#p01)**

**arXiv 2017** · Paper

Seq2SQL 根据一个自然语言问题和一张表的列名生成 SQL。它分别选择聚合操作和目标列，再生成 WHERE 筛选条件。由于交换多个 AND 条件的顺序不影响结果，作者在训练时执行生成的 SQL，用结果是否正确来指导条件生成，并在 WikiSQL 上测试模型能否查询未见过的表。

[![Seq2SQL: Generating Structured Queries from Natural Language Using Reinforcement Learning · 图 3](../../assets/papers/P01_fig3.png)](https://arxiv.org/pdf/1709.00103#page=3)

> **读图**　图 3 中的车手姓名决定筛选条件。要数出结果，模型还要分别选出 COUNT 和被统计的 Engine 列。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/1709.00103) · 主主题 · [SQL 生成与约束解码](#text-to-sql) · [模型训练与数据构建](#model-training)

---

<a id="item-p06"></a>

**[PICARD: Parsing Incrementally for Constrained Auto-Regressive Decoding from Language Models](../papers.md#p06)**

**EMNLP 2021** · Paper

语言模型生成 SQL 时可能引用不存在的列，或把子句写错顺序。PICARD 在每一步生成时检查得分靠前的候选词元，逐步解析 SQL 前缀，排除违反词法、语法或表列引用规则的候选。作者在 Spider 和 CoSQL 上报告，加入这一步检查后，T5 的查询匹配率有所提高。

[![PICARD: Parsing Incrementally for Constrained Auto-Regressive Decoding from Language Models · 图 2](../../assets/papers/P06_fig2.png)](https://aclanthology.org/2021.emnlp-main.779.pdf#page=2)

> **读图**　图 2 中，灰格表示候选未进入检查范围。红叉表示解析失败，绿勾表示保留原有模型分数。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2021.emnlp-main.779/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ServiceNow/picard) · 主主题 · [SQL 生成与约束解码](#text-to-sql) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p07"></a>

**[RESDSQL: Decoupling Schema Linking and Skeleton Parsing for Text-to-SQL](../papers.md#p07)**

**AAAI 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p07) · Paper

多表查询需要同时选对表和字段，还要确定如何组合 SQL 操作。RESDSQL 先根据问题给表和字段打分，筛选并排序后交给 T5。解码器先生成含关键字和占位符的查询骨架，再据此生成完整 SQL，最后从候选中选出第一条可执行的查询。

[![RESDSQL: Decoupling Schema Linking and Skeleton Parsing for Text-to-SQL · 图 2](../../assets/papers/P07_fig2.png)](https://arxiv.org/pdf/2302.05965#page=3)

> **读图**　图 2 从下往上读。底部对表列排序，顶部先生成红色的 SQL 骨架，再补齐蓝色的查询细节。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2302.05965) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/RESDSQL) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p08"></a>

**[Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](../papers.md#p08)**

**NeurIPS 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p08) · Paper

BIRD 用真实数据库中的问题检验模型能否生成结果正确、执行高效的 SQL。题目要求模型处理带单位或格式不一致的字段值，并利用随题提供的领域知识。作者分别比较查询结果和执行耗时，用两项指标衡量模型在大型数据库上的表现。

[![Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs · 图 2](../../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

> **读图**　图 2 将提问与编写 SQL 分给不同的标注者。两组人都要先通过各自的培训考核，才进入正式标注。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/AlibabaResearch/DAMO-ConvAI/tree/main/bird) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p47"></a>

**[A Survey on Employing Large Language Models for Text-to-SQL Tasks](../papers.md#p47)**

**ACM Computing Surveys 2025** · Paper

这篇综述沿提示工程和微调两条路线梳理大语言模型如何把问题转成 SQL。前者按输入准备、推理生成和结果处理拆解，后者按训练目标、训练方法、数据来源和模型评估组织。作者对照 Spider 1.0、BIRD 和 Spider 2.0 榜单，讨论表与列的匹配、候选纠错和执行反馈在不同任务中的作用。

[![A Survey on Employing Large Language Models for Text-to-SQL Tasks · 图 1](../../assets/papers/P47_fig1.png)](https://arxiv.org/pdf/2407.15186#page=3)

> **读图**　图 1 左侧关注推理时怎样组合问题、库表和示例，右侧关注怎样准备训练数据并评估微调后的模型。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3737873) · 主主题 · [SQL 生成与约束解码](#text-to-sql) · [模型训练与数据构建](#model-training)

---

<a id="item-p48"></a>

**[Text-to-SQL in the Era of Large Language Models: A Survey of Reasoning-Centric and Efficiency-Centric Approaches](../papers.md#p48)**

**Electronics 2026** · Paper

这篇综述按研究目标将大模型 Text-to-SQL 方法分为两类。一类改进问题理解、表列匹配、候选搜索和验证，另一类研究如何在数据、算力或部署约束下获得和使用这些能力。作者对照文献中的准确率和资源报告，说明比较系统时应核对模型、数据划分、候选预算以及是否计入重试和验证开销。

[![Text-to-SQL in the Era of Large Language Models: A Survey of Reasoning-Centric and Efficiency-Centric Approaches · 图 4](../../assets/papers/P48_fig4.png)](https://mdpi-res.com/d_attachment/electronics/electronics-15-05003/article_deploy/electronics-15-05003.pdf#page=11)

> **读图**　图 4 左侧按推理任务组织方法，右侧按资源开销组织方法。对照两侧可同时考察候选搜索的收益和计算代价。

[![](../../assets/icons/file.svg) 论文原文](https://www.mdpi.com/2079-9292/15/21/5003) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p133"></a>

**[Next-Generation Database Interfaces: A Survey of LLM-Based Text-to-SQL](../papers.md#p133)**

**TKDE 2025** · Paper

这篇综述从问题歧义、表列关系、复杂 SQL 和跨领域迁移四个难点出发，梳理大模型如何把自然语言问题转换为数据库查询。作者将上下文学习拆成任务分解、提示优化、推理增强和执行反馈四类做法，再与预训练、数据增强和多任务微调等训练方法对照。论文还区分了比较 SQL 结构、核对执行结果和衡量执行效率的指标，说明不同基准各自检验哪些能力。

[![Next-Generation Database Interfaces: A Survey of LLM-Based Text-to-SQL · 图 3](../../assets/papers/P133_fig3.png)](https://arxiv.org/pdf/2406.08426#page=3)

> **读图**　图 3　分类树上方按数据集特征和评价方式整理基准，下方按上下文学习与微调拆分技术路线。每个分支列出代表工作，可沿同一方法的多个分支查看它组合了哪些技术。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/TKDE.2025.3609486) · 主主题 · [SQL 生成与约束解码](#text-to-sql) · [模型训练与数据构建](#model-training)

---

<a id="item-o04"></a>

**[Dataherald](../projects.md#o04)**

项目

Dataherald 提供面向关系数据库的自然语言转 SQL 接口。引擎按数据库连接检索相似问题及其示例 SQL，并取回管理员指令。选表工具按问题与表描述的向量相似度筛选候选表，再调整示例 SQL 引用表的相关性分数。智能体可查看表结构、核对字段取值，并根据试执行报错修改查询。

[![Dataherald · 核心图](../../assets/projects/O04.png)](https://raw.githubusercontent.com/Dataherald/dataherald/f8946182e6db55522b88cd5a831c788339b8fc42/services/engine/docs/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Dataherald/dataherald) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o05"></a>

**[Vanna（原仓库已归档）](../projects.md#o05)**

项目

Vanna 2.0 让应用沿用已有登录身份提供自然语言查数。工具注册表按用户组筛选模型可见的工具，执行前再核验权限。模型生成 SQL 后，查询工具把非空 SELECT 结果制成表格，另存 CSV 供绘图工具读取，只将预览和文件名交给模型。工具授权与行级过滤需分开处理，随附的 SQLite 执行器直接执行传入的 SQL。

[![Vanna（原仓库已归档） · 核心图](../../assets/projects/O05.png)](https://raw.githubusercontent.com/vanna-ai/vanna/365d0617c1a4567ffee1b19b40c27feb4206bfcf/img/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/vanna-ai/vanna) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o23"></a>

**[SQLBot](../projects.md#o23)**

项目

SQLBot 将对话中的追问补全为本轮分析意图，用提取的业务词及同义词匹配数据表，再用完整意图检索相似问法及对应的 SQL 示例。模型结合表结构、术语和示例生成 SQL。后端从语句中解析实际引用的表，在启用清单检查时核对访问范围，再按请求返回 SQL、查询结果或图表。

[![SQLBot · 核心图](../../assets/projects/O23.png)](https://github.com/user-attachments/assets/8bc40db1-2602-4b68-9802-b9be36281967)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/dataease/SQLBot) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b01"></a>

**[WikiSQL](../benchmarks.md#b01)**

评测 · [提出论文 · arXiv 2017](../papers.md#p01)

WikiSQL 测试模型能否把自然语言问题转成单表 SQL。按榜单规则，模型推理时只接收问题和表结构，不能直接读取表中数据。模型逐题提交目标列、聚合操作和筛选条件。执行准确率统计查询结果与参考答案一致的比例，逻辑形式准确率统计查询与参考查询完全匹配的比例。不同查询可能在同一张表上碰巧得到相同结果。

[![](../../assets/icons/github.svg) 评测来源](https://github.com/salesforce/WikiSQL) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b03"></a>

**[CoSQL](../benchmarks.md#b03)**

评测 · [提出论文 · EMNLP-IJCNLP 2019](../papers.md#p03)

CoSQL 用训练时未见的数据库测试多轮查询。模型根据库表结构和对话历史，逐轮为可查询的问题生成 SQL。遇到歧义时，输入可包含用户已确认的澄清内容。榜单按单问和整段对话分别统计忽略常量值的 SQL 结构匹配率和带值执行匹配率。另两项任务按 BLEU、逻辑正确率和语法评分评价查询结果解说，按准确率评价用户对话行为分类。

[![CoSQL · 核心图](../../assets/papers/P03_fig1.png)](https://aclanthology.org/D19-1204.pdf#page=1)

[![](../../assets/icons/file.svg) 评测来源](https://yale-lily.github.io/cosql) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b04"></a>

**[BIRD](../benchmarks.md#b04)**

评测 · [提出论文 · NeurIPS 2023](../papers.md#p08) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p08)

BIRD 要求模型根据单轮自然语言问题和数据库结构生成可执行的 SQL。模型需处理格式不统一的字段值，原论文分别测试提供和不提供外部知识提示的情形。执行准确率（EX）统计预测查询与参考查询在给定数据库上结果集相同的题目比例。原版 VES 仅对结果正确的查询按相对耗时计分，官网后续测试改用 R-VES。

[![BIRD · 核心图](../../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

[![](../../assets/icons/file.svg) 评测来源](https://bird-bench.github.io/) · 主主题 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b17"></a>

**[TERN](../benchmarks.md#b17)**

评测 · [提出论文 · arXiv 2026](../papers.md#p81)

TERN 收录来自 32 个工业时序数据库的 13,182 组自然语言问题与参考查询。模型根据问题和数据库模式，按目标方言的语法及可用时序算子生成查询。基础、标准和分析三个子集分别考查简单查询、中等难度查询和多步时序运算。执行成功率（SER）统计能运行的预测占比，执行准确率（EX）要求结果与参考查询一致。

[![](../../assets/icons/github.svg) 评测来源](https://github.com/chris265100/TSSDA) · 主主题 · [SQL 生成与约束解码](#text-to-sql) · [复杂查询分解与构造](#complex-sql)

---

<a id="item-w16"></a>

**[Awesome Text2SQL](../resources.md#w16)**

学习资源

按综述、经典模型、基础模型和微调等栏目整理自然语言转 SQL 的研究资料。读者可查找 Spider 等数据集的论文、代码和下载入口，对照执行准确率与精确匹配率的定义，并从实践项目中找到微调工具。

[![](../../assets/icons/github.svg) 资源入口](https://github.com/eosphoros-ai/Awesome-Text2SQL) · 主主题 · [SQL 生成与约束解码](#text-to-sql) · [模型训练与数据构建](#model-training)

---

<a id="item-w17"></a>

**[Awesome-LLM-based-Text2SQL](../resources.md#w17)**

学习资源

这份大模型 Text-to-SQL 资料清单按上下文学习和微调两类方法整理论文，另列综述、原始数据集和追加标注的数据集。读者可按 BIRD、Spider 等基准查阅各方法的成绩，并获取论文、代码和开源项目链接。

[![](../../assets/icons/github.svg) 资源入口](https://github.com/DEEP-PolyU/Awesome-LLM-based-Text2SQL) · 主主题 · [SQL 生成与约束解码](#text-to-sql) · [模型训练与数据构建](#model-training)

---

<a id="item-p03"></a>

**[CoSQL: A Conversational Text-to-SQL Challenge Towards Cross-Domain Natural Language Interfaces to Databases](../papers.md#p03)**

**EMNLP-IJCNLP 2019** · Paper

多轮查数时，用户可能省略上文提过的条件，也可能中途改变查询范围。CoSQL 收集了用户与 SQL 专家的对话，记录专家如何追问含糊的需求、执行查询并解释结果。作者在训练时未见过的数据库上分别评测模型能否识别用户意图、结合对话历史生成 SQL，以及用自然语言说明查询和结果。

[![CoSQL: A Conversational Text-to-SQL Challenge Towards Cross-Domain Natural Language Interfaces to Databases · 图 1](../../assets/papers/P03_fig1.png)](https://aclanthology.org/D19-1204.pdf#page=1)

> **读图**　图 1 中，用户确认仍只考虑有电视休息室的宿舍后，专家用 EXCEPT 排除其中有自习室的宿舍。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/D19-1204/) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p04"></a>

**[Representing Schema Structure with Graph Neural Networks for Text-to-SQL Parsing](../papers.md#p04)**

**ACL 2019** · Paper

相似的问题在不同数据库中可能需要连接不同的表。作者把表和字段表示为图节点，用边记录字段归属和主外键关系，再根据问题给节点加权。解码器结合图中的关联和已选的表与字段，决定接下来引用哪些表和字段。作者在 Spider 开发集上观察到，准确率的提升主要来自多表查询。

[![Representing Schema Structure with Graph Neural Networks for Text-to-SQL Parsing · 图 3](../../assets/papers/P04_fig3.png)](https://aclanthology.org/P19-1448.pdf#page=3)

> **读图**　图 3 从已选的学期表出发。要统计注册人数，解码器还需沿外键找到记录学生与学期对应关系的中间表。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/P19-1448/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/benbogin/spider-schema-gnn) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p05"></a>

**[RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers](../papers.md#p05)**

**ACL 2020** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p05) · Paper

RAT-SQL 将自然语言问题转换为 SQL，重点解决模型面对未见过的数据库时如何选对表和字段。它把问题中的词与表名、字段名及字段取值相匹配，再通过关系感知自注意力将这些线索与表的主外键关系共同编码。树形解码器利用编码结果选择表和字段，按 SQL 语法生成查询。

[![RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers · 图 4](../../assets/papers/P05_fig4.png)](https://aclanthology.org/2020.acl-main.677.pdf#page=6)

> **读图**　图 4 的树展开到 WHERE 时，解码器用下方的问题与字段表示给各列打分，决定条件落在哪一列。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2020.acl-main.677/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Microsoft/rat-sql) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p10"></a>

**[Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation](../papers.md#p10)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p10) · Paper

作者在相同数据集上比较了表结构怎样写进提示、怎样挑选示例，以及示例长度与执行准确率的关系。基于这些实验，DAIL-SQL 用建表语句描述目标数据库，结合问题相似度和预测 SQL 的结构挑选示例。示例只保留问题和 SQL，以减少提示长度。

[![Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation · 图 7](../../assets/papers/P10_fig7.png)](https://arxiv.org/pdf/2308.15363#page=12)

> **读图**　图 7 的横轴是平均提示长度，纵轴是执行准确率。同一面板内，越靠左上方的配置用越短的提示取得越高的准确率。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3641204.3641221) · 关联 · [SQL 生成与约束解码](#text-to-sql) · [模型训练与数据构建](#model-training)

---

<a id="item-p21"></a>

**[ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases](../papers.md#p21)**

**ACL System Demonstrations 2025** · Paper

ADEPT-SQL 面向企业数据库中的专业术语、复杂表结构和模型计算成本问题。系统依次进行领域术语扩展、相关表列匹配和历史查询检索，再将表结构提示、术语消歧和相似 SQL 示例组合起来，引导较小的开源模型生成查询。作者在石油工程领域的真实数据库上评测执行准确率。

[![ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases · 图 1](../../assets/papers/P21_fig1.png)](https://aclanthology.org/2025.acl-demo.27.pdf#page=2)

> **读图**　图 1 中，示例检索是否命中决定后续提示的内容。命中时带入历史问答，未命中时采用有针对性的零样本提示。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-demo.27/) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p22"></a>

**[Text-to-SQL for Enterprise Data Analytics](../papers.md#p22)**

**AAE Workshop @ KDD 2025** · Paper

LinkedIn 将库表元数据、历史查询、内部文档和代码组织成知识图谱，并通过聚类为不同团队和业务域确定相关数据表。查询智能体从图谱检索并排序上下文，生成 SQL，自动修正不存在的引用和语法错误；对话界面同时支持数据发现、查询编写和调试。作者通过内部评测及消融实验分析各组件的贡献。

[![Text-to-SQL for Enterprise Data Analytics · 图 2](../../assets/papers/P22_fig2.png)](https://arxiv.org/pdf/2507.14372#page=3)

> **读图**　图 2 中的修复路径取决于错误类型。发现不存在的表或列时，研究智能体会重新查询图谱，补充有效的结构信息。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2507.14372) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p23"></a>

**[EntSQL: A Benchmark for Grounding Text-to-SQL in Long-Context Enterprise Knowledge](../papers.md#p23)**

**arXiv 2026** · Paper

企业里的指标口径、报表规则和业务术语常写在内部文档中。EntSQL 把来自五个业务领域的问题、数据库、参考 SQL 和业务说明配成中英对齐样例，要求模型从长文档中找到适用规则，再写出查询。作者用执行结果比较模型在不同知识输入条件下的表现。

[![EntSQL: A Benchmark for Grounding Text-to-SQL in Long-Context Enterprise Knowledge · 图 1](../../assets/papers/P23_fig1.png)](https://arxiv.org/pdf/2606.03363#page=3)

> **读图**　图 1 从业务问题出发，将专家编写的 SQL 与证据、文档配对。后续翻译和交叉复核让中英文版本指向同一项业务要求。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.03363) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p35"></a>

**[GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL](../papers.md#p35)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p35) · Paper

一条能运行的 SQL 也可能把筛选已有平均分误写成重新计算平均分。GBV-SQL 将问题拆解后生成查询，再把 SQL 反译成自然语言，逐项对照用户原意。验证器结合执行结果在初稿和修订稿中择一，检查器再修复格式与执行错误。作者还审查了 Spider 和 BIRD 中的问题、标准 SQL 和数据库错误对评分的影响。

[![GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL · 图 2](../../assets/papers/P35_fig2.png)](https://aclanthology.org/2026.acl-long.837.pdf#page=2)

> **读图**　图 2 把反译后的语义比较放在执行检查之前。前一步决定保留哪份草稿，后一步处理格式或执行问题。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.837/) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p55"></a>

**[CHESS: Contextual Harnessing for Efficient SQL Synthesis](../papers.md#p55)**

**arXiv 2024** · Paper

CHESS 从问题中提取关键词，在数据库中查找对应取值，并从目录中检索字段解释。面对大型数据库，它先筛列、选表，再确定生成 SQL 所需的字段。候选查询若报错或返回空集，模型会依据执行反馈修订。在算力充足的配置中，模型还会针对候选间的语义差异编写自然语言测试，选出通过测试最多的查询。

[![CHESS: Contextual Harnessing for Efficient SQL Synthesis · 图 2](../../assets/papers/P55_fig2.png)](https://arxiv.org/pdf/2405.16755#page=5)

> **读图**　图 2 围绕最快圈速查询展开。前段用取值和字段说明缩小范围，后段用自然语言测试比较不同候选的含义。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2405.16755) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ShayanTalaei/CHESS) · 关联 · [SQL 生成与约束解码](#text-to-sql) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p64"></a>

**[Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL](../papers.md#p64)**

**arXiv 2026** · Paper

把问题拆成子问题再组合 SQL，能否提高查询准确率？作者固定数据库、表结构上下文和最终验证流程，比较直接生成、选择性分解和默认分解。试验中，分解解决了部分直接生成失败的问题，也引入了新错误，整体准确率未显著提高，推理耗时增加。

[![Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL · 图 1](../../assets/papers/P64_fig1.png)](https://arxiv.org/pdf/2611.38183#page=3)

> **读图**　图 1 的两条路径从相同上下文出发，在验证前重新汇合。这样可把中间是否拆分问题作为比较重点。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.38183) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p107"></a>

**[SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence](../papers.md#p107)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p107) · Paper

用户连续问数时，常省略上一轮的筛选条件或使用含义不明确的业务术语。SiriusBI 从对话中补齐条件，检索业务知识并按需追问，再根据领域和标注数据选择直接生成 SQL 或先构造语义表示。分析模块根据查询结果拆分任务，调用统计和预测工具生成报告。

[![SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence · 图 2](../../assets/papers/P107_fig2.png)](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf#page=3)

> **读图**　图 2　上方从对话补全走向意图澄清，中间的知识库为选表和查询提供业务定义。下方将 SQL 结果交给数据准备与分析工具。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TencentBigData-SiriusAI/SiriusBI) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p108"></a>

**[Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models](../papers.md#p108)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p108) · Paper

面对陌生数据库，TiInsight 先从列到表再到整个库逐层归纳数据含义。系统用这些摘要识别歧义并拆解问题，筛出相关表列后生成 SQL，再根据执行计划与运行反馈修正查询。TiChart 根据结果列的类型和绘图规则选择图表。

[![Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models · 图 1](../../assets/papers/P108_fig1.png)](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf#page=3)

> **读图**　图 1　左侧按列、表、库汇总数据上下文。右侧自下而上展示问题拆解、TiSQL 查询与 TiChart 可视化。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p111"></a>

**[SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification](../papers.md#p111)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p111) · Paper

两条 SQL 在同一份数据上返回相同结果，换一份数据就可能出现差异。SpotIt 逐步扩大数据库规模上限，用约束求解寻找使两条查询产生不同结果的实例，再实际运行查询排除虚假反例。若未找到反例，验证结论只适用于给定边界和支持的 SQL 语义。

[![SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification · 图 3](../../assets/papers/P111_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/70e692da44c19710386648694e2b899b-Paper-Conference.pdf#page=6)

> **读图**　图 3　预测查询与参考查询进入有界验证器。找到候选反例后重新执行两条查询，只有结果确实不同才判为有效反例。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/70e692da44c19710386648694e2b899b-Abstract-Conference.html) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p115"></a>

**[Grounding Natural Language to SQL Translation with Data-Based Self-Explanations](../papers.md#p115)**

**ICDE 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p115) · Paper

一条 SQL 即使能运行，也可能答非所问。CycleSQL 依次执行候选查询，追溯产生结果的原始记录，把筛选、连接和聚合条件补入自然语言解释。推断模型据此核对原问题，选择首个通过验证的候选，若均未通过则回退至原首选。

[![Grounding Natural Language to SQL Translation with Data-Based Self-Explanations · 图 3](../../assets/papers/P115_fig3.png)](https://arxiv.org/pdf/2411.02948#page=3)

> **读图**　图 3　数据追踪器为结果找到来源，语义增强器补充查询操作。验证器根据解释决定接受当前 SQL 或继续检验下一条。

[![](../../assets/icons/file.svg) 论文原文](https://ieeexplore.ieee.org/document/11113103) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Kaimary/CycleSQL) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p116"></a>

**[ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement](../papers.md#p116)**

**KDD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p116) · Paper

直接让模型重写 SQL 有时会把正确查询改错。ErrorLLM 将问题和表列关系建图，把查询解析为语法树，用合成错误训练检测器，再结合静态检查定位错误节点。系统提取相关子树、表列和示例，按优先级修复，未检出错误时保留原查询。

[![ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement · 图 2](../../assets/papers/P116_fig2.png)](https://arxiv.org/pdf/2603.03742#page=4)

> **读图**　图 2　左侧用合成样例训练错误标记。右侧示例将 2010 年新加坡大奖赛拆为年份和赛事名称两个条件，并补入按名次排序的子句。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818164) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/DEEP-PolyU/ErrorLLM) · 关联 · [SQL 生成与约束解码](#text-to-sql) · [模型训练与数据构建](#model-training)

---

<a id="item-p127"></a>

**[KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers](../papers.md#p127)**

**ACL 2021** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p127) · Paper

KaggleDBQA 从八个真实数据库收集问题，保留缩写列名和领域编码，让提问者看列说明和样本行，避免直接照抄原列名。研究者将列说明拼到列名后，重新计算问题与列的匹配关系，再用其他数据库做领域适配，用少量目标库样例微调。实验在同一测试集上分别比较这些步骤，检查模型能否选对字段并补齐隐含条件。

[![KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers · 图 1](../../assets/papers/P127_fig1.png)](https://aclanthology.org/2021.acl-long.176.pdf#page=2)

> **读图**　图 1　要找出威斯康星州获得联邦拨款最多的学区，先按州代码连接两张表，再用列说明将拨款总额对应到 t_fed_rev，降序排列并取第一行。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2021.acl-long.176/) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p128"></a>

**[Dr.Spider: A Diagnostic Evaluation Benchmark towards Text-to-SQL Robustness](../papers.md#p128)**

**ICLR 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p128) · Paper

Dr.Spider 从 Spider 开发集构造约 1.5 万对样例，覆盖数据库、自然语言问题和 SQL 三类变化。改列名或换种问法时，模型需要保持原有查询含义，而改变排序方向或返回数量时，问题和参考 SQL 同步修改，模型也应相应调整查询。研究者逐类比较改动前后的执行准确率，并统计原本答对的样例中还有多少能继续答对。

[![Dr.Spider: A Diagnostic Evaluation Benchmark towards Text-to-SQL Robustness · 图 1](../../assets/papers/P128_fig1.png)](https://arxiv.org/pdf/2301.08881#page=2)

> **读图**　图 1　PICARD 原先能查出最年轻的三名获胜者及排名。改列名后模型遗漏限制，改问法后选错字段，要求返回八人时则把人数误解为年龄。

[![](../../assets/icons/file.svg) 论文原文](https://openreview.net/forum?id=Wc5bmZZU9cy) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/awslabs/diagnostic-robustness-text-to-sql) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p130"></a>

**[SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL](../papers.md#p130)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p130) · Paper

当生成的 SQL 选错字段或遗漏筛选步骤时，仅凭最终语句很难定位哪一步出了错。SHARE 用三个小模型依次把 SQL 转为类似 pandas 的操作序列、核对表列引用，再结合问题修正操作逻辑。原生成模型根据修订后的序列重写 SQL，作者在四个跨库查询基准上评测单轮修订的效果。

[![SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL · 图 2](../../assets/papers/P130_fig2.png)](https://aclanthology.org/2025.acl-long.552.pdf#page=3)

> **读图**　图 2　左侧展示如何通过回译、掩码与错误扰动构造训练样本。右侧展示三个小模型如何依次展开操作、修正表列与调整逻辑，再把修订后的操作序列反馈给 SQL 生成模型。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.552/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/quge2023/SHARE) · 关联 · [SQL 生成与约束解码](#text-to-sql) · [模型训练与数据构建](#model-training)

---

<a id="item-p132"></a>

**[Benchmarking Text-to-SQL under Role-Based Access Control](../papers.md#p132)**

**PACMMOD 2026 · SIGMOD 2027** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p132) · Paper

同一个问题交给不同岗位的用户，有人可以查询，有人应被拒绝。研究者依据数据库结构生成角色和权限，经人工复核后，将每道题与各角色配对，解析参考 SQL 涉及的表、列和操作来确定授权状态。评测分别检查查询结果、权限违规和误拒，并比较向模型展示全部库结构与仅展示授权部分的差异。

[![Benchmarking Text-to-SQL under Role-Based Access Control · 图 1](../../assets/papers/P132_fig1.png)](https://arxiv.org/pdf/2607.22115#page=3)

> **读图**　图 1　左侧从数据库结构生成角色和策略，并依据参考 SQL 为角色与问题的组合标注授权状态。右侧收集模型的查询或拒绝响应，分开统计执行正确性与权限合规性。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3837098) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/2020dfff/RBAC-Text2SQL-Benchmark) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-i02"></a>

**[Curate an effective Genie Agent](../reports.md#i02)**

报告 · Databricks

Databricks 建议从少量表和常见业务问题入手配置 Genie Agent。用列描述和同义词帮助 Genie 选列，用知识库中的 SQL 表达式统一指标和筛选口径，再用完整查询示范复杂问法。对于销售分析缺少时间范围等情况，用文字规定何时追问。配置者检查生成的 SQL，将审核过的问题及不同问法用于回归测试。

[![](../../assets/icons/file.svg) 报告原文](https://docs.databricks.com/aws/en/genie-agents/best-practices) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-i05"></a>

**[Add and configure data sources in Fabric data agent](../reports.md#i05)**

报告 · Microsoft

Microsoft Fabric Data Agent 最多可组合五个数据源。指南按六类来源说明如何选源、限定查询范围和配置示例。SQL 服务按向量相似度检索问句与 SQL 示例，辅助生成 T-SQL。Power BI 语义模型的预览配置则允许在问题匹配时直接运行预写的 DAX。使用本体时，智能体依据实体绑定定位底层来源，由该来源按提问者权限执行查询。

[![](../../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-i08"></a>

**[Best Practices for SQL Generation with Select AI](../reports.md#i08)**

报告 · Oracle

Oracle Select AI 指南区分了两类多表查询问题。模型看不到表间关系时，可在 AI 配置中开启主外键元数据。若模型仍反复选错连接条件，可从 V$SQL 找出常用连接，按业务规则写入视图，并把常用指标公式定义为视图列。大型数据库还可按问题检索相关对象，给用户提问和模型回复留出上下文空间。

[![](../../assets/icons/file.svg) 报告原文](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-i22"></a>

**[Introducing DataHub Analytics Agent](../reports.md#i22)**

报告 · DataHub

为减少 SQL 能执行却用错收入口径或查到过期数据的情况，DataHub Analytics Agent 在生成 SQL 前通过 MCP 和 Agent Context Kit 查询企业目录，按术语表解释指标，优先选取文档齐全、负责人活跃的表，并在数据过期时提示用户。对话中遇到未定义的术语或缺失的表说明时，智能体向目录提交草案，供数据团队审核。

[![](../../assets/icons/file.svg) 报告原文](https://datahub.com/blog/datahub-analytics-agent/) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-i24"></a>

**[QueryGPT – Natural Language to SQL Using Generative AI](../reports.md#i24)**

报告 · Uber

随着 QueryGPT 收录的表和 SQL 示例增多，Uber 发现，直接用用户问题检索相似表结构和示例时，生成的 SQL 准确率下降。团队改为先按业务意图缩小检索范围，再让用户确认候选表，最后裁去宽表中的无关字段。评测时，团队还用人工核定的意图和表替换系统的选择，检查在输入正确的条件下，生成器仍会犯哪些错。

[![QueryGPT – Natural Language to SQL Using Generative AI · 核心图](../../assets/reports/I24.png)](https://tb-static.uber.com/prod/udam-assets/5ea07979-5144-470c-917e-21e634154bdd.png)

[![](../../assets/icons/file.svg) 报告原文](https://www.uber.com/us/en/blog/query-gpt/) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o01"></a>

**[DB-GPT](../projects.md#o01)**

项目

DB-GPT 让分析人员把指标口径和分析步骤分别保存为已发布的定义和可复用的工作流。生成 SQL 前，智能体可在当前数据源中查找业务术语，按版本读取指标公式与维度。查询工具检查 SQL 是否只读，执行后将结果预览交给模型，并保留 SQL 和结果表供用户复查。工作流可并行安排趋势分析与数据质量检查，再汇总复核数字。

[![DB-GPT · 核心图](../../assets/projects/O01.png)](https://raw.githubusercontent.com/eosphoros-ai/DB-GPT/6b2577eb06beeb22dfbb1b236acb8fa55885b83d/assets/readme-en/workflow.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/eosphoros-ai/DB-GPT) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o07"></a>

**[PandasAI](../projects.md#o07)**

项目

PandasAI 让用户用自然语言查询一个或多个数据框并生成图表。模型根据表信息和问题编写 Python 代码，按提示用 SQL 完成关联、分组和聚合。程序检查代码中是否调用指定的查询函数，对普通数据框用 DuckDB 执行查询。若执行或解析结果时报错，系统会把代码和异常信息交回模型修改，在重试次数内重新执行。

[![PandasAI · 核心图](../../assets/projects/O07.png)](https://raw.githubusercontent.com/Sinaptik-AI/pandas-ai/bbbb771d31062d81f6fa19bafb40620d5cbe48f4/assets/histogram-chart.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Sinaptik-AI/pandas-ai) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o09"></a>

**[LlamaIndex · SQL 检索与联合查询](../projects.md#o09)**

项目

LlamaIndex 的表检索组件把各表的结构和说明建成索引，按问题选出相关表，再把表结构和可选的样例行、列值交给模型生成 SQL，避免把整个库的表结构塞进提示词。联合查询引擎还能用 SQL 查出的实体改写问题，例如先找出人口最多的城市，再查该市的文化活动，最后合并数据库和文档两边的回答。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/run-llama/llama_index) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o19"></a>

**[Datus Agent](../projects.md#o19)**

项目

Datus Agent 把表结构、参考 SQL、指标定义和业务规则组织成可检索的知识库，供不同业务域的子智能体生成 SQL、查询指标和制作报表。其中 AskMetrics 优先沿主题树匹配已有指标，核对计算公式与字段含义后选定分组和时间粒度，由 Dosi 编译并执行查询。若现有指标无法回答问题，默认会说明缺口，不自行编写 SQL 补算。

[![Datus Agent · 核心图](../../assets/projects/O19.png)](https://raw.githubusercontent.com/Datus-ai/Datus-agent/b3cfce5dff4d9f97872262e6c2b6b142c80680ad/docs/assets/datus_architecture.svg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Datus-ai/Datus-agent) · 关联 · [SQL 生成与约束解码](#text-to-sql) · [查询表示、改写与编译](#query-compilation)

---

<a id="item-o21"></a>

**[DataHub Analytics Agent](../projects.md#o21)**

项目

DataHub Analytics Agent 将自然语言问题转成 SQL，交给数据仓库执行，再根据结果生成图表。接入可选的 DataHub 目录后，智能体可检索指标定义，核对文档推荐的表与实际字段。若用户在对话中纠正了口径，智能体还可据此提议修订文档，经用户确认后写回目录，供后续查询检索。

[![DataHub Analytics Agent · 核心图](../../assets/projects/O21.png)](https://raw.githubusercontent.com/datahub-project/analytics-agent/90e34d49742852cd70b8ec506ba0ffaa1fe1bf90/docs/analytics-agent.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/datahub-project/analytics-agent) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o26"></a>

**[APEX-SQL](../projects.md#o26)**

项目

APEX-SQL 在匹配表列和生成 SQL 时都让智能体查询数据库，检验对字段用途和取值格式的假设。模型先把问题拆成不依赖具体表名的计算步骤，再按表并行探查，汇总证据选出所需字段。生成阶段，程序按计划中的关键词匹配 SQL 编写提示，智能体根据查询结果和报错决定继续探查、修改候选或确认答案。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Tencent/APEX-SQL-Project) · 关联 · [SQL 生成与约束解码](#text-to-sql) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-o29"></a>

**[MERIT](../projects.md#o29)**

项目

MERIT 为多轮自然语言转 SQL 智能体训练两套记忆选择器。任务开始时，智能体按用户问题检索完整交互轨迹，参考过去的解题策略。每轮行动前，它结合当前问题、上一轮动作和观察，查找相似情境下的工具调用及结果。两层都先按向量相似度召回候选，再用 PPO 训练的选择器筛选，训练信号分别来自任务最终奖励和过程奖励模型。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/YiboWANG214/MERIT) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o33"></a>

**[Data Agent Kit](../projects.md#o33)**

项目

Data Agent Kit 为编程智能体提供 Google 数据云技能和 MCP 工具，可按自然语言要求生成 dbt 转换、BigQuery SQL 和建模笔记本。对需要反复查看查询结果的分析，技能要求智能体在能执行单元时逐步核对输出，再决定下一步。独立文件模式下，插件先写完整笔记本，等用户运行并保存后再读取结果、定位错误。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b11"></a>

**[VLD-Bench](../benchmarks.md#b11)**

评测 · [提出论文 · PACMMOD (SIGMOD) 2026](../papers.md#p19) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p19)

VLD-Bench 在 BIRD 和 Spider 的问句中引入拼写错误、改述等 18 类取值差异，共生成 2,020 题。系统可检索数据库索引，返回候选值。评测统计候选值的精确率，每题找齐参考 SQL 所需的全部值才算完全召回。端到端测试按生成 SQL 与参考 SQL 执行结果一致的比例计分，适合比较同一系统在改写前后的表现。

[![](../../assets/icons/github.svg) 评测来源](https://github.com/athenarc/experimental-analysis-of-value-linking) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b12"></a>

**[EntSQL](../benchmarks.md#b12)**

评测 · [提出论文 · arXiv 2026](../papers.md#p23)

EntSQL 覆盖五个企业业务领域。模型根据中文或英文问题、数据库结构和企业长文档，找出适用的业务规则，生成 SQL，在提供的 SQLite 库上执行并提交 CSV 结果。论文按每题一条最终查询计算执行准确率，结果经规范化后与参考查询结果一致即判对，未指定排序时忽略行序。公开数据集未附标准答案，本地脚本可检查提交格式。

[![EntSQL · 核心图](../../assets/papers/P23_fig1.png)](https://arxiv.org/pdf/2606.03363#page=3)

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/XuWave/Rethinking_Enterprise_Text_to_SQL) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b14"></a>

**[FINCH 2.0](../benchmarks.md#b14)**

评测 · [提出论文 · arXiv 2026](../papers.md#p60)

评测在合成金融数据库上逐轮回放英文对话。模型根据完整库表结构、当前问题和同一话题下的用户前文，提交 SQLite 查询、提出澄清问题或解释拒答原因。追问不会改变后续对话。原题及其所有对抗变体均须选对动作，可回答时查询结果与参考结果按单元格计算的 F₂ 还须达到 0.80，才算该轮通过。整段对话须每轮都通过。

[![FINCH 2.0 · 核心图](../../assets/papers/P60_fig1.png)](https://arxiv.org/pdf/2612.14463#page=2)

[![](../../assets/icons/file.svg) 评测来源](https://arxiv.org/abs/2612.14463) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b15"></a>

**[CAREFUL](../benchmarks.md#b15)**

评测 · [提出论文 · NeurIPS 2026](../papers.md#p69) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p69)

智能体接收自然语言请求，可在操作预算内查阅表结构和规则、执行只读 SQL、向模拟用户追问，最后提交查询、写入数据或拒绝违规请求。评测覆盖并发更新、访问控制、数据完整性与执行效率，逐项核对操作、数据库终态、耗时和后续问答。每个请求的必检项全部合格才算任务通过，另按权重计算部分得分。并发事件按预设时点触发。

[![](../../assets/icons/github.svg) 评测来源](https://github.com/haonanw98/careful-bench) · 关联 · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b16"></a>

**[ABISS](../benchmarks.md#b16)**

评测 · [提出论文 · arXiv 2026](../papers.md#p82)

ABISS 用基于 BIRD 和 Spider 构造的自然语言问题，测试文本转 SQL 系统能否区分可回答、有歧义和无法回答的问题。系统最多可向模拟用户追问三次。可回答题和歧义题按最终 SQL 的执行结果与用户意图对应的参考结果是否等价计分，允许多返回列。无法回答时须解释原因，由掌握隐藏信息的评审模型多数表决。

[![ABISS · 核心图](../../assets/papers/P82_fig2.png)](https://arxiv.org/pdf/2607.23340#page=5)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction) · 关联 · [SQL 生成与约束解码](#text-to-sql)

**同页相关资料**

- [Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task](#item-p02) · EMNLP 2018
- [StructGPT: A General Framework for Large Language Model to Reason over Structured Data](#item-p09) · EMNLP 2023
- [MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL](#item-p56) · COLING 2025
- [TSSDA: An Autonomous Agent for Constructing a Time-Series Text-to-SQL Benchmark](#item-p81) · arXiv 2026
- [DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction](#item-p93) · NeurIPS 2023 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p93)
- [You Only Read Once (YORO): Learning to Internalize Database Knowledge for Text-to-SQL](#item-p95) · NAACL 2025
- [CodeS: Towards Building Open-source Language Models for Text-to-SQL](#item-p96) · SIGMOD 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p96)
- [SQL-R1: Training Natural Language to SQL Reasoning Model By Reinforcement Learning](#item-p97) · NeurIPS 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p97)
- [OpenTab: Advancing Large Language Models as Open-domain Table Reasoners](#item-p113) · ICLR 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p113)
- [LEAF-SQL: Level-Wise Exploration with Adaptive Fine-Graining for Text-to-SQL Skeleton Prediction](#item-p114) · ICDE 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p114)
- [ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL](#item-p129) · ICLR 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p129)
- [WrenAI](#item-o02)
- [XiYan-SQL](#item-o03)
- [SQLCoder](#item-o06)
- [MARS-SQL](#item-o16)
- [SquRL](#item-o27)
- [Spider](#item-b02)
- [DevRev NL2SQL](#item-b20)

[↑ 返回主题导航](#top)

<a id="table-reasoning"></a>

## 表格理解与推理 · Table Understanding & Reasoning

如何读懂表格结构，结合多行多列的信息计算答案？

<a id="item-p09"></a>

**[StructGPT: A General Framework for Large Language Model to Reason over Structured Data](../papers.md#p09)**

**EMNLP 2023** · Paper

StructGPT 为知识图谱、数据表和关系数据库提供不同的读取接口。模型先根据问题选取关系、表或字段，再读取相应记录，将返回的数据转成文本，继续取证或生成答案。在数据库任务中，这个过程最终输出可执行的 SQL。

[![StructGPT: A General Framework for Large Language Model to Reason over Structured Data · 图 1](../../assets/papers/P09_fig1.png)](https://aclanthology.org/2023.emnlp-main.574.pdf#page=4)

> **读图**　图 1 底部的接口决定每次返回哪些数据。上方循环把返回值转成文本，让模型选择继续读取还是作答。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2023.emnlp-main.574/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCAIBox/StructGPT) · 主主题 · [表格理解与推理](#table-reasoning) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p12"></a>

**[Text2SQL is Not Enough: Unifying AI and Databases with TAG](../papers.md#p12)**

**arXiv 2024** · Paper

TAG 研究同时需要数据库计算和语言理解的问题，例如汇总票房最高的经典爱情片的影评。系统先把请求转成查询，再结合数据库操作与语言模型找到相关记录，最后根据记录生成回答。论文用人工编写的查询流程验证了这一思路，并分别评估可精确判分和需要定性判断的问题。

[![Text2SQL is Not Enough: Unifying AI and Databases with TAG · 图 1](../../assets/papers/P12_fig1.png)](https://arxiv.org/pdf/2408.14717#page=2)

> **读图**　图 1 的电影案例把任务拆成选片和读评论。票房字段可以排序，判断影片是否经典、概括评论还需要语言模型。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2408.14717) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TAG-Research/TAG-Bench) · 主主题 · [表格理解与推理](#table-reasoning) · [查询表示、改写与编译](#query-compilation)

---

<a id="item-p46"></a>

**[ReAcTable: Enhancing ReAct for Table Question Answering](../papers.md#p46)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p46) · Paper

表格中的一列可能同时包含姓名和国家缩写，回答按国家统计的问题需要先拆出信息。ReAcTable 让模型每轮选择执行 SQL、运行 Python 或直接回答。执行器把变换后的中间表交回模型，供下一轮继续筛选和聚合，系统还可对多次尝试的答案进行投票。

[![ReAcTable: Enhancing ReAct for Table Question Answering · 图 1](../../assets/papers/P46_fig1.png)](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf#page=2)

> **读图**　图 1 先用 SQL 选出前十名车手，接着用 Python 拆出国家缩写，最后交回 SQL 按国家计数。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/yunjiazhang/ReAcTable) · 主主题 · [表格理解与推理](#table-reasoning)

---

<a id="item-p92"></a>

**[ST-Raptor: LLM-Powered Semi-Structured Table Question Answering](../papers.md#p92)**

**SIGMOD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p92) · Paper

面对多层表头或跨行跨列的表格，直接转成关系表可能丢失单元格的上下文。ST-Raptor 把表头与数据之间的层级关系编码成树，将问题拆成可执行的树操作，再从相关单元格生成答案。验证器检查执行过程，并尝试从答案反向重建问题，判断结果是否可靠。

[![ST-Raptor: LLM-Powered Semi-Structured Table Question Answering · 图 3](../../assets/papers/P92_fig3.png)](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/SIGMOD26-TQA.pdf#page=9)

> **读图**　图 3　上半部分将表格布局转成树。下半部分把子问题转成操作序列，检索子表并汇总答案，右侧验证器再检查操作和结果。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3769829) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/weAIDB/ST-Raptor) · 主主题 · [表格理解与推理](#table-reasoning)

---

<a id="item-p98"></a>

**[Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding](../papers.md#p98)**

**ICLR 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p98) · Paper

Chain-of-Table 用一张随推理过程变化的表来保存中间结果。模型先根据问题、当前表格和操作历史选择函数，再生成参数并执行筛选、分组或排序。下一轮直接读取处理后的表，直到能回答问题或核实陈述。论文在 WikiTQ 和 TabFact 上分别评测这两项能力。

[![Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding · 图 2](../../assets/papers/P98_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2024/file/f53fd88a4340063ecd258c0ae9948b40-Paper-Conference.pdf#page=5)

> **读图**　图 2　左侧根据表格和操作历史选择下一步函数，右侧为选定的函数填入参数。执行结果成为下一轮的输入。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f53fd88a4340063ecd258c0ae9948b40-Abstract-Conference.html) · 主主题 · [表格理解与推理](#table-reasoning)

---

<a id="item-p113"></a>

**[OpenTab: Advancing Large Language Models as Open-domain Table Reasoners](../papers.md#p113)**

**ICLR 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p113) · Paper

OpenTab 处理没有指定证据表的问答与事实核验。系统检索候选表和样本行，逐表生成从选列到聚合的多级 SQL，并按问题与 SQL 的相似度重排表。复杂查询失败或返回空结果时，系统回退到较简单的查询，再结合执行结果、表结构与样本行作答。

[![OpenTab: Advancing Large Language Models as Open-domain Table Reasoners · 图 1](../../assets/papers/P113_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2024/file/055ff1d86ca33e84c744cf8cca65ec8f-Paper-Conference.pdf#page=2)

> **读图**　图 1　检索器找到相关表，行筛选器挑选样本，生成器编写 SQL。阅读模块用查询结果比较球员在两项赛事中的胜场。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/055ff1d86ca33e84c744cf8cca65ec8f-Abstract-Conference.html) · 主主题 · [表格理解与推理](#table-reasoning) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p118"></a>

**[MultiHiertt: Numerical Reasoning over Multi Hierarchical Tabular and Textual Data](../papers.md#p118)**

**ACL 2022** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p118) · Paper

MultiHiertt 从企业年报构建问答样本，为每道题标注支撑证据与推理步骤。例如，要计算上一年获得资金最多的部门销售额增加了多少，模型须先在资金表中确定部门，再到销售表中找到两年的对应数据。基线 MT2Net 将单元格与各级行列表头写成句子，连同正文检索证据，再选择抽取原文片段或生成并执行算术程序。

[![MultiHiertt: Numerical Reasoning over Multi Hierarchical Tabular and Textual Data · 图 3](../../assets/papers/P118_fig3.png)](https://aclanthology.org/2022.acl-long.454.pdf#page=6)

> **读图**　图 3　左侧问题要求先按资金额确定部门，再计算销售额增量。检索模块从表格和正文筛选证据，右侧推理模块按答案类型选择片段抽取或程序计算。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2022.acl-long.454/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/psunlpgroup/MultiHiertt) · 主主题 · [表格理解与推理](#table-reasoning)

---

<a id="item-p44"></a>

**[AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework](../papers.md#p44)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p44) · Paper

用户问哪个国家二月获得的奖牌最多，表里却只在选手姓名旁标出国家代码，日期和奖牌数也可能格式不一。AutoPrep 先把问题写成类似 SQL 的分析草稿，逐个子句确定要派生、规范化或保留哪些列。不同智能体分工编写和执行 Python 代码，依据报错修正程序，再把处理后的表交给问答模型。

[![AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework · 图 4](../../assets/papers/P44_fig4.png)](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf#page=6)

> **读图**　图 4 的奖牌统计需要按国家和月份分组。流程先从姓名旁提取国家代码，并统一日期和计数格式，再把表交给分析器。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/AutoPrep) · 关联 · [表格理解与推理](#table-reasoning)

---

<a id="item-p99"></a>

**[SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation](../papers.md#p99)**

**NeurIPS Datasets and Benchmarks 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p99) · Paper

SpreadsheetBench 从 Excel 论坛整理了 912 条操作指令，保留多表布局、格式等实际文件特征。作者为适合变换数据的题目构造多份测试文件，执行同一段代码并核对指定区域。评测既记录通过部分用例的得分，也统计所有用例都通过的指令比例。

[![SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation · 图 2](../../assets/papers/P99_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2024/file/ac840df270ac537dd74530a15c332684-Paper-Datasets_and_Benchmarks_Track.pdf#page=4)

> **读图**　图 2　从论坛问题和原始附件出发，标注者整理输入、目标区域和参考答案，再改变数据，逐份执行并核对同一个解法。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ac840df270ac537dd74530a15c332684-Abstract-Datasets_and_Benchmarks_Track.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/SpreadsheetBench) · 关联 · [表格理解与推理](#table-reasoning)

---

<a id="item-p131"></a>

**[Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning](../papers.md#p131)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p131) · Paper

表格问答中，选错一行就可能让后续计算出错。Table-Critic 先由判断智能体逐步检查推理过程，批评智能体按错误类型检索模板并定位首个错误。修订智能体从该步重新推导答案，检查通过后，整理智能体从修改记录中提炼模板供后续问题使用。

[![Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning · 图 1](../../assets/papers/P131_fig1.png)](https://aclanthology.org/2025.acl-long.853.pdf#page=2)

> **读图**　图 1　示例中，模型起初选错了球员所在的行。检查和批评智能体定位选行错误，修订智能体重新选择第 2 行并更新答案，下方展示模板树如何增添模板和分支。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.853/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Peiying-Yu/Table-Critic) · 关联 · [表格理解与推理](#table-reasoning)

[↑ 返回主题导航](#top)

<a id="complex-sql"></a>

## 复杂查询分解与构造 · Complex Query Decomposition & Construction

如何把多表连接、嵌套查询和聚合拆成子问题，再组合成完整查询？

<a id="item-p02"></a>

**[Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task](../papers.md#p02)**

**EMNLP 2018** · Paper

Spider 用来检验模型能否在训练时未见过的数据库上生成复杂 SQL。作者围绕 200 个多表数据库人工编写并复核问题与查询，覆盖多表连接、分组和嵌套查询。将同一数据库的所有问题分到同一集合后，论文测试的六种模型的整条 SQL 精确匹配率都低于按样例随机划分时的结果。

[![Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task · 图 2](../../assets/papers/P02_fig2.png)](https://aclanthology.org/D18-1425.pdf#page=3)

> **读图**　图 2 把 SQL 复核与问句改写分开。前者检查查询逻辑，后者检查自然语言是否准确表达了查询意图。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/D18-1425/) · 主主题 · [复杂查询分解与构造](#complex-sql) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p13"></a>

**[Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](../papers.md#p13)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p13) · Paper

Spider 2.0 让模型在真实项目环境中完成企业数据库任务。模型需要查阅库表元数据、SQL 方言文档和项目代码，执行一条或多条查询，并根据运行结果修改代码。作者用 632 个任务评测了这一过程。

[![Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows · 图 1](../../assets/papers/P13_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/46c10f6c8ea5aa6f267bcdabcb123f97-Paper-Conference.pdf#page=2)

> **读图**　图 1 把方言文档和项目代码放在查询环境里。模型可在执行过程中继续查阅这些材料，修正下一条语句。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · 主主题 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-p26"></a>

**[Structure-Guided Large Language Models for Text-to-SQL Generation](../papers.md#p26)**

**ICML 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p26) · Paper

SGU-SQL 分别将用户问题的句法与语义依赖、数据库的表列关系表示为图，再对齐问题中的概念与库表。系统按 SQL 语法把复杂查询拆成子任务，将相关结构和子任务写入提示，指导语言模型生成完整查询。

[![Structure-Guided Large Language Models for Text-to-SQL Generation · 图 1](../../assets/papers/P26_fig1.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhang25k/zhang25k.pdf#page=3)

> **读图**　图 1 左侧的两张图分别描述问题和库表。对齐后的节点关系进入右侧的子任务提示，用来确定每步涉及的字段。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/zhang25k.html) · 主主题 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-p75"></a>

**[A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark](../papers.md#p75)**

**arXiv 2026** · Paper

企业系统把工单等对象存成嵌套字段，并通过多种关系连接，生成 SQL 时容易漏表或重复计数。作者构建 DevRev NL2SQL 基准，并设计每次只生成一条候选 SQL 的智能体。它按需读取子字段信息，执行前检查连接和聚合粒度，失败后根据错误类型与尝试记录补查表结构或修正查询。

[![A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark · 图 1](../../assets/papers/P75_fig1.png)](https://arxiv.org/pdf/2609.04641#page=5)

> **读图**　图 1 先区分离线目录整理和在线生成。沿在线流程的反馈箭头，可以看出哪些错误需要重新读取更多字段信息。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2609.04641) · 主主题 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-p93"></a>

**[DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction](../papers.md#p93)**

**NeurIPS 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p93) · Paper

DIN-SQL 先识别问题涉及的表、字段和取值，再将查询分为简单、复杂但不嵌套、复杂且嵌套三类。不同类别使用不同示例和生成步骤，嵌套问题先求解子问题，最后由模型检查并修正 SQL。作者在 Spider 和 BIRD 上评测执行结果，并逐一移除模块考察各步骤的影响。

[![DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction · 图 2](../../assets/papers/P93_fig2.png)](https://papers.neurips.cc/paper_files/paper/2023/file/72223cc66f63ca1aa59edaec1b3670e6-Paper-Conference.pdf#page=4)

> **读图**　图 2　字段匹配的结果进入分类与分解模块。三条生成路径对应三类查询，最后汇合到同一个纠错步骤。

[![](../../assets/icons/file.svg) 论文原文](https://papers.neurips.cc/paper_files/paper/2023/hash/72223cc66f63ca1aa59edaec1b3670e6-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/MohammadrezaPourreza/Few-shot-NL2SQL-with-prompting) · 主主题 · [复杂查询分解与构造](#complex-sql) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b02"></a>

**[Spider](../benchmarks.md#b02)**

评测 · [提出论文 · EMNLP 2018](../papers.md#p02)

Spider 要求模型根据单轮自然语言问题和指定数据库的表结构生成 SQL，可从 SQLite 库中查找条件值。按数据库划分时，测试库在训练中未出现，考查跨库生成多表连接、嵌套查询等复杂 SQL 的能力。原论文逐子句比较组成项集合，全部匹配才算整条正确，忽略值字符串。官方于 2020 年宣布改用测试套件准确率。

[![Spider · 核心图](../../assets/papers/P02_fig2.png)](https://aclanthology.org/D18-1425.pdf#page=3)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/taoyds/spider) · 主主题 · [复杂查询分解与构造](#complex-sql) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-b06"></a>

**[Spider 2.0](../benchmarks.md#b06)**

评测 · [提出论文 · ICLR 2025](../papers.md#p13) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p13)

Spider 2.0 把企业查数问题放进包含真实数据库、项目代码和文档的工作环境。智能体需要找到相关字段、辨认 SQL 方言，并通过一次或多次查询交付结果。不同赛道使用的数据库和工具环境不同。

[![](../../assets/icons/file.svg) 评测来源](https://spider2-sql.github.io/) · 主主题 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-b20"></a>

**[DevRev NL2SQL](../benchmarks.md#b20)**

评测 · [提出论文 · arXiv 2026](../papers.md#p75)

DevRev NL2SQL 用 900 道自然语言问题测试嵌套查询生成，涉及 Snowflake 中 15 类实体的数组展开和多跳关联。论文中的系统可查表结构、根据执行反馈修订 SQL。只有通过静态检查与改写、在实际数据库执行成功，且 GPT-5.2 根据问题、SQL、表结构和前五行结果判定答案正确，才算正确。论文附录列出发布计划，未提供数据下载地址。

[![](../../assets/icons/file.svg) 评测来源](https://arxiv.org/abs/2609.04641) · 主主题 · [复杂查询分解与构造](#complex-sql) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p20"></a>

**[From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data](../papers.md#p20)**

**EMNLP Industry 2026** · Paper

FLINT 面向复杂金融数据库中业务概念以不透明整数键存储、简单查询也需要多表关联的问题。系统用查找智能体将财务概念映射为参考表中的实际键值，检索专家编写的相似 SQL 模板，并沿外键链筛选相关表列，而非仅依赖名称相似度。作者用同一金融数据库上的两个数据集评测该系统，共涉及 359 个问题。

[![From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data · 图 1](../../assets/papers/P20_fig1.png)](https://aclanthology.org/2026.emnlp-industry.42.pdf#page=3)

> **读图**　图 1 的两路检索分别查相似查询与参考表，随后汇合到 SQL 生成。执行报错才会沿虚线回到修订环节。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-industry.42/) · 关联 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-p24"></a>

**[Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge](../papers.md#p24)**

**Findings of EMNLP 2026** · Paper

作者构建 BIRD-Ent 和 Spider-Ent，将原有评测扩展到企业级的海量候选库表、复杂表结构和分散业务知识场景，每个问题面对超过 4,000 列的检索范围。配套 DRAG 框架分别检索表结构和业务知识，再生成 SQL，以评估模型在大规模检索与复杂查询中的表现。

[![Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge · 图 2](../../assets/papers/P24_fig2.png)](https://aclanthology.org/2026.findings-emnlp.1971.pdf#page=3)

> **读图**　图 2 依次增加相似表、改写名称、把知识移入文档。三个步骤分别增加选表、识别字段和查找规则的难度。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-emnlp.1971/) · 关联 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-p56"></a>

**[MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL](../papers.md#p56)**

**COLING 2025** · Paper

复杂问题涉及多步计算，过长的数据库模式还会把无关列带入 SQL。MAC-SQL 在模式过长时先筛选相关表和字段，再把问题拆成子问题，逐步合成查询。修正智能体调用 SQLite 检查查询并根据反馈改写错误 SQL。作者还用三个角色的指令样本微调 Code Llama，得到 SQL-Llama。

[![MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL · 图 2](../../assets/papers/P56_fig2.png)](https://aclanthology.org/2025.coling-main.36.pdf#page=2)

> **读图**　图 2 中，Selector 控制输入规模，Decomposer 组合子查询，Refiner 再利用数据库反馈改写生成结果。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.coling-main.36/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/wbbeyourself/MAC-SQL) · 关联 · [复杂查询分解与构造](#complex-sql) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p77"></a>

**[PExA: Parallel Exploration Agent for Complex Text-to-SQL](../papers.md#p77)**

**ACL 2026** · Paper

为减少复杂查询逐步探查数据库的等待时间，PExA 把用户问题拆成可独立验证的测试项，并行生成和执行短 SQL。规划器根据返回内容决定是否还需补测，生成器再依据已验证的测试结果合成完整查询。系统执行最终 SQL，并将其反译成自然语言核对原问题。

[![PExA: Parallel Exploration Agent for Complex Text-to-SQL · 图 1](../../assets/papers/P77_fig1.png)](https://aclanthology.org/2026.acl-short.48.pdf#page=3)

> **读图**　图 1 中，短查询的结果先回到规划器，由它决定是否补测。完整 SQL 还需经过执行和语义核对。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-short.48/) · 关联 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-p106"></a>

**[Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL](../papers.md#p106)**

**Findings of ACL 2026** · Paper

Memo-SQL 将问题分别按实体、嵌套层次和关系操作拆解，逐步执行子查询并检查结果。合成完整 SQL 后，系统用问题和查询骨架检索过去的错误、正确写法及修复建议，据此修改候选，再按不同解法的一致性选择结果。整个过程无需微调模型。

[![Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL · 图 2](../../assets/papers/P106_fig2.png)](https://aclanthology.org/2026.findings-acl.253.pdf#page=3)

> **读图**　图 2　左侧展示三种分解路径，中间通过执行反馈修订子查询，右侧先组合完整查询，再用历史修复案例逐条校正。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-acl.253/) · 关联 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-b09"></a>

**[BIRD-Ent](../benchmarks.md#b09)**

评测 · [提出论文 · Findings of EMNLP 2026](../papers.md#p24)

BIRD-Ent 从 BIRD 扩展出包含大量候选表的数据库环境，把解题所需的外部知识拆入文档。系统需要同时找到相关表和业务规则，再生成 SQL。

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent) · 关联 · [复杂查询分解与构造](#complex-sql)

---

<a id="item-b10"></a>

**[Spider-Ent](../benchmarks.md#b10)**

评测 · [提出论文 · Findings of EMNLP 2026](../papers.md#p24)

Spider-Ent 从 Spider 构建更大的候选表集合，引入分层命名、缩写和冗余表列，考查模型在相似结构中定位字段并生成 SQL 的能力。

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent) · 关联 · [复杂查询分解与构造](#complex-sql)

**同页相关资料**

- [A Semantic-Layer-Mediated Agent for Natural Language to SQL over Heterogeneous Enterprise Databases](#item-p53) · arXiv 2026
- [CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL](#item-p88) · ICLR 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p88)
- [LEAF-SQL: Level-Wise Exploration with Adaptive Fine-Graining for Text-to-SQL Skeleton Prediction](#item-p114) · ICDE 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p114)
- [TERN](#item-b17)

[↑ 返回主题导航](#top)

<a id="query-compilation"></a>

## 查询表示、改写与编译 · Query Representation, Rewriting & Compilation

如何把中间表示、语义算子或一种 SQL 方言转换为目标引擎可执行的查询？

<a id="item-p27"></a>

**[QBridge: Bridging Natural Language and SQL via Gold Query Rewriting](../papers.md#p27)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p27) · Paper

QBridge 在用户问题和 SQL 之间加入一种称为 Gold Query 的结构化改写。训练时，教师模型根据参考 SQL 构造并验证改写，再训练小模型从用户问题生成这种表示。推理时，系统先核查改写，再生成 SQL，并结合执行反馈和语义一致性检查修订查询。

[![QBridge: Bridging Natural Language and SQL via Gold Query Rewriting · 图 1](../../assets/papers/P27_fig1.png)](https://aclanthology.org/2026.acl-long.402.pdf#page=4)

> **读图**　图 1 上半部用参考 SQL 训练改写器。下半部展示上线后的路径，系统会先检查改写，再据此生成查询。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.402/) · 主主题 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-p45"></a>

**[Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS](../papers.md#p45)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p45) · Paper

LOTUS 将筛选、连接、排序和聚合等数据库操作扩展为可接受自然语言条件的语义算子。每个算子以高质量参考算法定义预期行为，优化器在满足统计准确性要求的前提下选择成本更低的实现。作者展示了多种算子的加速方法；其准确性保证针对单个算子与参考算法的一致程度，而非整条查询的最终正确性。

[![Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS · 图 1](../../assets/papers/P45_fig1.png)](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf#page=2)

> **读图**　图 1 先检索相关论文，再按摘要中的基线比较筛选，最后汇总入选摘要。筛选条件决定哪些论文会进入最终综述。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/lotus-data/lotus) · 主主题 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-p53"></a>

**[A Semantic-Layer-Mediated Agent for Natural Language to SQL over Heterogeneous Enterprise Databases](../papers.md#p53)**

**arXiv 2026** · Paper

QUVI 面向物理表众多、字段含义不透明且 SQL 方言不同的企业数据库，将业务意图与物理执行分离。智能体先在人工维护的语义层上构造语义模型查询（SMQ），由确定性引擎编译为目标方言的 SQL；再检查、组合这些 SQL 并补写复杂分析逻辑，交给目标数据库执行。系统支持 SQLite、BigQuery 和 Snowflake 等后端。

[![A Semantic-Layer-Mediated Agent for Natural Language to SQL over Heterogeneous Enterprise Databases · 图 1](../../assets/papers/P53_fig1.png)](https://arxiv.org/pdf/2606.31041#page=2)

> **读图**　图 1 将语义层编译、查询路由和结果提交分开。编译器提供 SQL 片段，智能体还需补全最终查询，执行后再提交结果。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.31041) · 主主题 · [查询表示、改写与编译](#query-compilation) · [复杂查询分解与构造](#complex-sql)

---

<a id="item-p72"></a>

**[PARROT: A Benchmark for Evaluating LLMs in Cross-System SQL Translation](../papers.md#p72)**

**arXiv 2025** · Paper

PARROT 评测模型将已有 SQL 迁移到另一数据库方言后，查询能否执行并保持结果一致。作者从公开基准和企业迁移任务中筛选查询，结合规则工具、模型和人工修订生成参考译文，再用方言解析器与测试数据核对。基准分别报告目标系统可执行率和结果一致率。

[![PARROT: A Benchmark for Evaluating LLMs in Cross-System SQL Translation · 图 2](../../assets/papers/P72_fig2.png)](https://arxiv.org/pdf/2509.23338#page=4)

> **读图**　图 2 从公开查询和企业任务出发，经脱敏和标注得到方言对。语法核查与结果核查分别处理能否运行和含义是否一致。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2509.23338) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/OpenDataBox/PARROT) · 主主题 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-p100"></a>

**[Palimpzest: Optimizing AI-Powered Analytics with Declarative Query Processing](../papers.md#p100)**

**CIDR 2025** · Paper

Palimpzest 让开发者声明要从文本和图像中提取哪些字段、按什么条件过滤。系统把查询编译为逻辑计划，再为各个算子尝试不同模型、提示或生成的代码。它在样本上试跑候选方案，根据实测费用、耗时和质量估计选择执行计划。论文用房源检索展示不同约束下的选择。

[![Palimpzest: Optimizing AI-Powered Analytics with Declarative Query Processing · 图 1](../../assets/papers/P100_fig1.png)](https://www.vldb.org/cidrdb/papers/2025/p12-liu.pdf#page=2)

> **读图**　图 1　声明式程序经过编译和计划生成后，系统抽样运行候选计划，结合用户约束选出方案并返回关系表。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/cidrdb/papers/2025/p12-liu.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/palimpzest) · 主主题 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-p119"></a>

**[QUEST: Query Optimization in Unstructured Document Analysis](../papers.md#p119)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p119) · Paper

在法律文书等文本上执行查询时，同一属性在不同文档中的抽取成本可能差异很大。QUEST 先用文档摘要筛选来源，再从样本文档中找到包含目标属性的片段，用这些示例检索其他文档中的证据。执行时，系统逐篇估计抽取成本，结合条件通过率安排过滤顺序，并把连接条件转为可提前执行的过滤操作，减少无效抽取。

[![QUEST: Query Optimization in Unstructured Document Analysis · 图 1](../../assets/papers/P119_fig1.png)](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf#page=4)

> **读图**　图 1　上层展示文档与片段两级索引，中层从样本文档提取属性证据以检索相关片段。下层展示如何逐篇调整过滤顺序，以及将连接转化为过滤的过程。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/qiyandeng/QUEST) · 主主题 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-o11"></a>

**[MetricFlow](../projects.md#o11)**

项目

MetricFlow 是配合 dbt 项目使用的指标查询编译库。调用方指定指标、分组维度和时间范围，编译器依据语义模型寻找能提供指标输入的数据源，排除无法关联所需维度的方案，优先选择连接次数少的方案。它把连接、聚合和指标计算组织成数据流计划，优化后生成目标数据库方言的 SQL。

[![MetricFlow · 核心图](../../assets/projects/O11.png)](https://raw.githubusercontent.com/dbt-labs/metricflow/4dd212bdeac462b70c968410666d0f3ffc815ce8/assets/example_plan.svg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/dbt-labs/metricflow) · 主主题 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-b23"></a>

**[PARROT](../benchmarks.md#b23)**

评测 · [提出论文 · arXiv 2025](../papers.md#p72)

PARROT 主集含 598 对跨方言 SQL。系统根据源方言、目标方言和源 SQL，用规则或模型生成并提交目标 SQL，禁止针对测试集手工调优。论文分别统计译文在目标库中无兼容性错误的执行比例，以及查询结果与源库严格一致的比例。后者仅在有数据时核验，格式、精度和显示顺序都须一致。

[![PARROT · 核心图](../../assets/papers/P72_fig2.png)](https://arxiv.org/pdf/2509.23338#page=4)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/OpenDataBox/PARROT) · 主主题 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-p43"></a>

**[DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing](../papers.md#p43)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p43) · Paper

从长合同中一次提取多类条款容易遗漏内容。DocETL 接收用户用 YAML 描述的处理流程，智能体可按条款类型拆分抽取任务，或将长文分块、补入邻近上下文再汇总。系统为任务生成检查标准，在样本文档上比较候选方案，选出用于处理整批文档的流程。

[![DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing · 图 1](../../assets/papers/P43_fig1.png)](https://arxiv.org/pdf/2410.12189#page=2)

> **读图**　图 1 以按人汇总违规记录为例。优化器可以拆开抽取任务，也可以分块处理文档，随后继续评估新生成的操作。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3746405.3746426) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ucbepic/docetl) · 关联 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-p59"></a>

**[Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](../papers.md#p59)**

**arXiv 2026** · Paper

字节跳动以版本化领域知识定义证据、计划和结果三类契约，分别检查诊断依据是否充分、分析计划是否合法以及任务是否真正完成。系统按检查结果补取证据或修订计划，必要时由人授权操作；分析任务中，模型使用 Pacta 领域语言表达计划，编译器依据受信任的指标、维度和统计粒度定义确定性生成 SQL，最终以结果条件判断任务是否完成。

[![Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes · 图 1](../../assets/papers/P59_fig1.png)](https://arxiv.org/pdf/2612.10222#page=5)

> **读图**　图 1 中的检查状态决定下一步是补充证据、修改计划还是结束。虚线回路标出了允许重试的位置。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.10222) · 关联 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-i04"></a>

**[Conversational Analytics in Looker overview](../reports.md#i04)**

报告 · Google Cloud

Looker 对话分析让 Gemini 根据 LookML 字段定义和智能体指令，把业务用语映射到维度与度量。遇到“NY”这类可能指城市或州的取值，智能体可抽样检查字段或向用户追问。智能体选定字段、筛选条件、排序和返回条数后，Looker 按模型中的关联、聚合和权限规则生成并执行查询，再由 Gemini 解读结果。

[![](../../assets/icons/file.svg) 报告原文](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview) · 关联 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-o02"></a>

**[WrenAI](../projects.md#o02)**

项目

WrenAI 为已有智能体提供可共享的业务语义和查询引擎。团队用 MDL 定义模型、指标和表间关系，智能体检索相关定义与已确认的查询示例，针对逻辑模型编写 SQL。WrenAI 的 Rust 引擎展开模型和计算字段，规划器把展开结果写入公用表表达式（CTE），转换成目标数据库的 SQL 方言，再由连接器提交执行。

[![WrenAI · 核心图](../../assets/projects/O02.png)](https://raw.githubusercontent.com/Canner/WrenAI/2d0a3b0eca3ee5c4a1e75a21ebf5cb6575496112/misc/wren-ai-architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Canner/WrenAI) · 关联 · [查询表示、改写与编译](#query-compilation) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o08"></a>

**[MindsDB · MindsHub 查询引擎](../projects.md#o08)**

项目

MindsHub 工作台通过 MindsDB 查询引擎访问多个数据源。引擎把一条 SQL 拆成执行步骤，将数据源能处理的计算下推给原生引擎。跨库连接只能部分下推时，执行器从各源取回结果，按表别名区分同名列，再在本地按连接条件合并数据。源端不支持的语法仍可能报错。

[![MindsDB · MindsHub 查询引擎 · 核心图](../../assets/projects/O08.png)](https://raw.githubusercontent.com/mindsdb/data-vault/37ccd07febc9c4a20bd5c1fcd4f677efac553dc9/docs/assets/mindsdb-fqe.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/mindsdb/mindshub) · 关联 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-o12"></a>

**[Cube](../projects.md#o12)**

项目

Cube Core 将指标、维度、表间关联和访问规则写入共享语义模型，BI 工具、应用和智能体可通过 SQL、REST 或 GraphQL 复用同一套业务定义。处理 REST 查询时，编译器根据度量能否累加、维度是否齐全和时间粒度是否兼容，判断能否从预聚合表计算结果，再生成 SQL 和参数交给执行层。

[![Cube · 核心图](../../assets/projects/O12.png)](https://raw.githubusercontent.com/cube-js/cube/f792d845370a8d629d4065db44fc01d59e5433ef/.github/assets/cube-core-schema.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/cube-js/cube) · 关联 · [查询表示、改写与编译](#query-compilation)

---

<a id="item-o24"></a>

**[Lightdash](../projects.md#o24)**

项目

Lightdash 让仪表盘和分析智能体共用 dbt 或 Lightdash YAML 中定义的指标、维度和表连接。智能体选定字段和筛选条件后，查询工具先核对模型，后端再根据所选字段和强制筛选条件确定要连接的表，生成 SQL。核心 BI 可开源自托管，云版提供智能体，自托管实例在生产环境使用该智能体工具需企业订阅。

[![Lightdash · 核心图](../../assets/projects/O24.png)](https://raw.githubusercontent.com/lightdash/lightdash/9aa6abcb2972cc00f21cc0bd9209a80723a0b5a1/static/screenshots/lightdash_preview.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/lightdash/lightdash) · 关联 · [查询表示、改写与编译](#query-compilation)

**同页相关资料**

- [Text2SQL is Not Enough: Unifying AI and Databases with TAG](#item-p12) · arXiv 2024
- [Datus Agent](#item-o19)

[↑ 返回主题导航](#top)

<a id="model-training"></a>

## 模型训练与数据构建 · Model Training & Data Construction

如何构建训练样本并利用示范、偏好或执行反馈训练查询模型？

<a id="item-p38"></a>

**[OmniSQL: Synthesizing High-quality Text-to-SQL Data at Scale](../papers.md#p38)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p38) · Paper

为了让模型学会处理不同领域和难度的查询，作者从网页表格推演业务场景，构造带主外键的关系数据库，再按复杂度生成 SQL。系统为每条 SQL 生成不同风格的提问，筛选语义一致的表述，并按执行结果投票选出推理过程。作者将这些样本整理成 SynSQL-2.5M，并与 Spider 和 BIRD 样本一起微调出 OmniSQL 系列模型。

[![OmniSQL: Synthesizing High-quality Text-to-SQL Data at Scale · 图 1](../../assets/papers/P38_fig1.png)](https://arxiv.org/pdf/2503.02240#page=4)

> **读图**　图 1 从数据表逐步构造 SQL、问题和推理说明。每一步各有筛选条件，前一步留下的样本决定下一步的输入。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3749646.3749723) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/OmniSQL) · 主主题 · [模型训练与数据构建](#model-training)

---

<a id="item-p39"></a>

**[OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision](../papers.md#p39)**

**PVLDB 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p39) · Paper

只有问题和标准 SQL 的训练样本，难以教会模型如何筛选字段和比较候选查询。OpenSQL 从这些样本合成表列选择、不同 SQL 写法和候选比较的训练数据。推理时，模型先筛表再细查字段，按公用表表达式、子查询和普通查询等写法生成候选，逐对检查子句和语义，选出最终 SQL。

[![OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision · 图 1](../../assets/papers/P39_fig1.png)](https://www.vldb.org/pvldb/vol19/p1628-li.pdf#page=3)

> **读图**　图 1 上方把多种 SQL 写法送入两两比较，下方标明各环节的训练样本来源。两部分对照可看出比较器怎样获得监督信号。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3801059.3801074) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/OpenSQL) · 主主题 · [模型训练与数据构建](#model-training) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p40"></a>

**[STaR-SQL: Self-Taught Reasoner for Text-to-SQL](../papers.md#p40)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p40) · Paper

为让模型学会把复杂问题拆成查询步骤，STaR-SQL 让模型自行生成推理说明和 SQL，用答案正确的样本微调生成器。对初次生成失败的样本，训练时以参考 SQL 为提示重新生成说明，减少简单问题在训练集中的占比。系统还用正误样本训练验证器，推理时从多个候选中选出得分最高的 SQL。

[![STaR-SQL: Self-Taught Reasoner for Text-to-SQL · 图 2](../../assets/papers/P40_fig2.png)](https://aclanthology.org/2025.acl-long.1187.pdf#page=4)

> **读图**　图 2 中，初次失败的样本有两种用途。参考 SQL 可帮助重新生成推理过程，失败记录也可作为验证器的反例。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.1187/) · 主主题 · [模型训练与数据构建](#model-training) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p65"></a>

**[CAPER: Clause-Aligned Process Supervision for Text-to-SQL](../papers.md#p65)**

**arXiv 2026** · Paper

查询执行结果只能说明整条 SQL 是否答对，很难据此找出出错的子句。CAPER 在语法树上给正确查询注入错误，也尝试修复失败查询中最早出现偏差的子句，用这些改动构造子句级偏好数据。训练出的 CAPER-9B 能定位可疑子句，为生成模型提供过程奖励，也能给候选查询排序。

[![CAPER: Clause-Aligned Process Supervision for Text-to-SQL · 图 2](../../assets/papers/P65_fig2.png)](https://arxiv.org/pdf/2606.03327#page=3)

> **读图**　图 2 从成功与失败轨迹提取子句级信号。训练出的奖励模型评价中间步骤，执行结果则负责评价整条查询。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.03327) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/banrichard/RL-NL2SQL) · 主主题 · [模型训练与数据构建](#model-training) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p67"></a>

**[BIRD-RL: Scaling Agentic Reinforcement Learning over Stateful Data-Centric Environments](../papers.md#p67)**

**arXiv 2026** · Paper

BIRD-RL 研究如何在数据库状态会随操作改变的环境中训练智能体。系统采用轨迹级持久执行基础设施，在隔离不同训练轨迹数据库状态的同时安全复用数据库副本，并通过四阶段强化学习课程交替训练基础推理和基于交互反馈的探索能力。作者在 BIRD-CRITIC 等任务上评测 SQL 调试和生成能力。

[![BIRD-RL: Scaling Agentic Reinforcement Learning over Stateful Data-Centric Environments · 图 1](../../assets/papers/P67_fig1.png)](https://arxiv.org/pdf/2610.29426#page=2)

> **读图**　图 1 左侧逐步引入交互训练，右侧说明数据库副本如何分配和恢复。同一轨迹可以观察自己的改动，后续轨迹从恢复后的状态开始。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2610.29426) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/bird-bench/BIRD-RL) · 主主题 · [模型训练与数据构建](#model-training)

---

<a id="item-p73"></a>

**[MSI-SQL: Unleashing Data Potential of Large Language Models for Text-to-SQL via Multi-Task Self-Iterative Generation](../papers.md#p73)**

**Findings of EMNLP 2026** · Paper

单轮采样难以为复杂查询生成正确的训练样本。MSI-SQL 反复采样、执行并筛选结果与参考 SQL 一致的样本，每轮从初始模型重新训练，同时让模型学习补全被遮蔽的表名和连接条件。推理时再对模型自己的候选做遮蔽和补全，按候选间执行结果的相似度选出最终 SQL。

[![MSI-SQL: Unleashing Data Potential of Large Language Models for Text-to-SQL via Multi-Task Self-Iterative Generation · 图 1](../../assets/papers/P73_fig1.png)](https://aclanthology.org/2026.findings-emnlp.2390.pdf#page=3)

> **读图**　图 1 右侧区分了两种补全任务。训练时可遮蔽参考查询，推理时只能从模型自己的候选出发，再根据结果相似度投票。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-emnlp.2390/) · 主主题 · [模型训练与数据构建](#model-training) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p81"></a>

**[TSSDA: An Autonomous Agent for Constructing a Time-Series Text-to-SQL Benchmark](../papers.md#p81)**

**arXiv 2026** · Paper

时序查询的时间窗口、采样间隔和算子组合相互约束，直接套用已有查询容易产生重复或无效样本。TSSDA 把语法和语义依赖组织成生成步骤，根据已有样本分布和执行反馈调整下一步选择，并在相似的时序条件下复用生成经验。作者据此构建 TERN，将问句与时序 SQL 配对，分基础、标准和分析三档评测。

[![TSSDA: An Autonomous Agent for Constructing a Time-Series Text-to-SQL Benchmark · 图 2](../../assets/papers/P81_fig2.png)](https://arxiv.org/pdf/2611.02132#page=4)

> **读图**　图 2 将工业数据结构和语法约束转换成可选步骤。执行反馈与历史经验共同影响下一步选用哪种时序操作。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.02132) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/chris265100/TSSDA) · 主主题 · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p95"></a>

**[You Only Read Once (YORO): Learning to Internalize Database Knowledge for Text-to-SQL](../papers.md#p95)**

**NAACL 2025** · Paper

YORO 把理解目标数据库的工作移到训练阶段。它根据表结构和实际取值合成问句与 SQL，训练面向特定数据库的模型。推理时只提供数据库标识和问题，模型从参数中调用学到的表列知识。作者在 Spider、KaggleDBQA 和 BIRD 上比较了这种做法与每次输入表结构的差异。

[![You Only Read Once (YORO): Learning to Internalize Database Knowledge for Text-to-SQL · 图 2](../../assets/papers/P95_fig2.png)](https://aclanthology.org/2025.naacl-long.94.pdf#page=3)

> **读图**　图 2　左侧用合成数据训练数据库专家，回答时只需传入库标识与问题。右侧对照流程在每次提问时都检索取值并序列化表结构。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.naacl-long.94/) · 主主题 · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p96"></a>

**[CodeS: Towards Building Open-source Language Models for Text-to-SQL](../papers.md#p96)**

**SIGMOD 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p96) · Paper

CodeS 在代码模型上继续训练 SQL、自然语言和代码语料，再把与问题相关的表、字段和数据库取值组织成提示。进入新领域时，既可以从业务问题生成 SQL，也可以用查询模板反推问题。论文分别评估监督微调和少样本提示两种用法，并测试模型对数据库结构与问法变化的适应性。

[![CodeS: Towards Building Open-source Language Models for Text-to-SQL · 图 3](../../assets/papers/P96_fig3.png)](https://arxiv.org/pdf/2402.16347#page=5)

> **读图**　图 3　预训练与数据库提示共同服务于微调和少样本推理。右上角展示了如何从自然语言问题或 SQL 模板扩充新领域样本。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3654930) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/codes) · 主主题 · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p97"></a>

**[SQL-R1: Training Natural Language to SQL Reasoning Model By Reinforcement Learning](../papers.md#p97)**

**NeurIPS 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p97) · Paper

多表连接和嵌套查询往往有多种写法。SQL-R1 为同一问题采样多条推理路径，把输出格式、能否执行、结果是否正确和推理长度合成奖励，用组内相对得分更新模型。作者比较了冷启动和合成数据的影响，并在 Spider、BIRD 及改写问题上测试生成的 SQL。

[![SQL-R1: Training Natural Language to SQL Reasoning Model By Reinforcement Learning · 图 1](../../assets/papers/P97_fig1.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf#page=2)

> **读图**　图 1　上方展示监督微调如何学习示例，另一条路径把候选查询送入数据库，执行反馈参与下一轮训练。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/IDEA-FinAI/SQL-R1) · 主主题 · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p129"></a>

**[ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL](../papers.md#p129)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p129) · Paper

ROUTE 研究如何让小型开源模型在生成 SQL 时减少选错表列和写错子句的情况。作者从问题与 SQL 配对中构建四类训练样本，让同一个模型学习表列匹配、查询生成、纠错与续写。推理时，模型合并直接选出的表列与初稿引用的表列，生成并检查查询，对涉及三张及以上表的查询再尝试截断续写。

[![ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL · 图 1](../../assets/papers/P129_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/212b143b5a5d6b88feb0fb1441b9756e-Paper-Conference.pdf#page=3)

> **读图**　图 1　左侧将过滤和合成后的样例用于四项任务的联合微调。右侧展示从表列匹配到查询纠错的流程，涉及超过两张表的查询还进入续写分支。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/212b143b5a5d6b88feb0fb1441b9756e-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/D2I-ai/Route) · 主主题 · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o06"></a>

**[SQLCoder](../projects.md#o06)**

项目

SQLCoder 是 Defog 为自然语言转 SQL 训练的模型系列。示例脚本把带有字段说明和表连接提示的建表语句与问题一起交给 SQLCoder-7B-2，通过束搜索生成一条查询。本地服务则从用户所选表的元数据重建表结构，只把表名、列名和类型写入提示，因此模型看不到用户补充的字段说明。服务调用数据库执行生成的 SQL，返回查询和结果。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/defog-ai/sqlcoder) · 主主题 · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o16"></a>

**[MARS-SQL](../projects.md#o16)**

项目

MARS-SQL 用多轮数据库交互训练自然语言转 SQL 模型。模型可先发出试探查询，依据执行结果调整下一步，再提交最终 SQL。训练时，程序比较候选与参考查询在同一数据库上返回的行集合，为同题多条轨迹计算奖励。推理时可按执行结果投票，或让生成式奖励模型结合推理记录与执行反馈，按回答“是”的概率挑选候选。

[![MARS-SQL · 核心图](../../assets/projects/O16.png)](https://raw.githubusercontent.com/YangHaolin0526/MARS-SQL/0ece2afaba42b66ec99c8cbc3252ea091f1ba4c0/figs/sql_agent0925.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/YangHaolin0526/MARS-SQL) · 主主题 · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p29"></a>

**[SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL](../papers.md#p29)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p29) · Paper

当问题中的名称与库内取值不同，或连接多个表时遇到同名列，SQL-TRAIL 会先执行试探性查询，再根据返回值或报错修改 SQL。作者用教师模型的多轮示范训练小模型调用数据库，再用强化学习同时奖励最终执行结果正确和在题目难度允许的轮次内完成查询。

[![SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL · 图 2](../../assets/papers/P29_fig2.png)](https://aclanthology.org/2026.acl-long.1677.pdf#page=4)

> **读图**　图 2 的例子先查询部门名称，随后遇到同名列报错。模型据此修正连接时的列引用，下方给出学习这些操作的训练过程。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1677/) · 关联 · [模型训练与数据构建](#model-training)

---

<a id="item-p30"></a>

**[MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training](../papers.md#p30)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p30) · Paper

多轮查询中，一条能执行的 SQL 也可能漏掉用户在前几轮指定的条件。MTSQL-R1 先用模型自己生成并答对的轨迹做监督微调，再用过程和结果奖励训练模型。模型执行候选查询，检查返回结果，再对照历史实体与条件核验，发现冲突就修改并重新执行，最后提交本轮 SQL。

[![MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training · 图 2](../../assets/papers/P30_fig2.png)](https://aclanthology.org/2026.acl-long.1563.pdf#page=3)

> **读图**　图 2 中间的对话展示了两种反馈。数据库报错帮助纠正字段名，对话记忆则用于检查修改后是否仍满足前文要求。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1563/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/taichengguo/MTSQL-R1) · 关联 · [模型训练与数据构建](#model-training)

---

<a id="item-p31"></a>

**[MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL](../papers.md#p31)**

**ICML 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p31) · Paper

面对涉及多表连接和子查询的问题，MARS-SQL 用三个智能体分担表列筛选、SQL 生成和候选验证。生成智能体通过多轮强化学习，学会执行中间查询并依据返回值或错误调整下一步。验证智能体读入问题和完整交互轨迹，按判为正确的平均概率排序，返回得分最高的轨迹中的 SQL。

[![MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL · 图 2](../../assets/papers/P31_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yang26dh/yang26dh.pdf#page=3)

> **读图**　图 2 中，生成智能体与数据库的多轮交互形成多条轨迹。验证智能体比较完整轨迹，再从得分最高的一条取出 SQL。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/yang26dh.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/YangHaolin0526/MARS-SQL) · 关联 · [模型训练与数据构建](#model-training) · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p32"></a>

**[Beyond Static Pipelines: Learning Dynamic Workflows for Text-to-SQL](../papers.md#p32)**

**ICML 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p32) · Paper

SquRL 针对固定 Text-to-SQL 工作流难以同时适应简单、复杂及分布外问题的限制，训练模型在推理时从候选方法组件中动态构建工作流。作者设计规则奖励，并在每轮训练中随机屏蔽部分候选组件，鼓励模型探索不同组合，同时利用伪奖励提高训练效率。实验比较动态构建与固定工作流在常规、复杂和分布外问题上的表现。

[![Beyond Static Pipelines: Learning Dynamic Workflows for Text-to-SQL · 图 2](../../assets/papers/P32_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wang26eg/wang26eg.pdf#page=5)

> **读图**　图 2 上方以固定流程为参照。下方的策略可以为不同问题选用不同组件，因此简单问题可以省去部分计算步骤。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/wang26eg.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/LLM-Cube/SquRL) · 关联 · [模型训练与数据构建](#model-training)

---

<a id="item-p66"></a>

**[DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping](../papers.md#p66)**

**NeurIPS 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p66) · Paper

训练 SQL 诊断模型时，给整段回答同一个奖励可能让正确判断和错误理由一起得到强化。DiagSQL 把回答拆成格式、正误标签、错误类型与理由等片段，分别给对应词元分配奖励，并根据错误共现关系调整评分。验证器输出结构化诊断，供上游模型修订 SQL。

[![DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping · 图 3](../../assets/papers/P66_fig3.png)](https://neurips.cc/virtual/2026/poster/155455)

> **读图**　图 3 左侧展示验证器怎样把诊断结果交还生成器。右侧将标签、错误类别和理由分别打分，避免正确的标签掩盖错误的解释。

[![](../../assets/icons/file.svg) 论文原文](https://neurips.cc/virtual/2026/poster/155455) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/MrBlankness/DiagSQL) · 关联 · [模型训练与数据构建](#model-training)

---

<a id="item-p68"></a>

**[Closing the Reflection Gap: A Free Calibration Bonus for Agentic RL](../papers.md#p68)**

**arXiv 2026** · Paper

RefGRPO 研究智能体获得工具反馈后仍可能错误判断自身答案的反思偏差。训练时将智能体的自我判断与真实任务结果比较，判断一致便获得额外校准奖励，并动态调整奖励权重。该机制不需要额外的奖励模型、模型裁判或人工标注，旨在同时改善任务表现与自我判断的准确性。

[![Closing the Reflection Gap: A Free Calibration Bonus for Agentic RL · 图 1](../../assets/papers/P68_fig1.png)](https://arxiv.org/pdf/2606.14211#page=1)

> **读图**　图 1 的四格把答案对错与自评对错分开。即使查询答错，只要模型准确识别了错误，仍能获得自评奖励。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.14211) · 关联 · [模型训练与数据构建](#model-training)

---

<a id="item-p71"></a>

**[SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications](../papers.md#p71)**

**NeurIPS 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p71) · Paper

用户报告 SQL 问题时，模型需要根据故障描述和原查询判断哪里出错，并保留用户原意。BIRD-CRITIC 在新数据库环境中重现真实问题，要求修订后的 SQL 通过该任务的全部测试。作者还构建 SIX-GYM，从正确查询反推故障，借助修复计划生成交互轨迹并微调出 BIRD-FIXER。

[![SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications · 图 2](../../assets/papers/P71_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bfbf4ec87e1e331f0b1adc483b53b6b-Paper-Conference.pdf#page=3)

> **读图**　图 2 将用户报告里的故障移入新的数据库环境。问题、错误查询、参考修复和测试随环境一起重写，以便复现并验证同一类错误。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · 关联 · [模型训练与数据构建](#model-training)

---

<a id="item-p123"></a>

**[Scaling Generalist Data-Analytic Agents](../papers.md#p123)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p123) · Paper

DataMind 从电子表格和数据库中提取字段与样本行，把前一项任务的输出用作下一项的输入，生成多步分析问题。模型为每道题生成多条调用 Python 或 SQL 的分析轨迹，依据答案一致性和执行格式筛选训练样本。训练初期侧重模仿示范，随后逐渐提高强化学习的权重，让智能体根据代码运行结果探索其他解法。

[![Scaling Generalist Data-Analytic Agents · 图 2](../../assets/papers/P123_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/193cfa5ed44972ebcdac6d8516535b9c-Paper-Conference.pdf#page=3)

> **读图**　图 2　上半部分把表格转为多步问题，并筛选带有执行反馈的示范轨迹。下半部分展示智能体如何与解释器交互，同时接受专家示范和奖励信号的指导。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/193cfa5ed44972ebcdac6d8516535b9c-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/zjunlp/DataMind) · 关联 · [模型训练与数据构建](#model-training)

---

<a id="item-o27"></a>

**[SquRL](../projects.md#o27)**

项目

SquRL 训练小型语言模型按问题和数据库模式编排 Text-to-SQL 工作流。模型可以从不同方案中选取解析、生成和优化组件，组合出适合当前问题的流程。训练时先用问题与工作流配对做监督微调，再结合组件列表的格式分和 Squrve 后端的评测分更新策略。推理时，Squrve 的 ForkGatherAgent 探索多条候选流程，由选择器选出最终 SQL。

[![SquRL · 核心图](../../assets/projects/O27.png)](https://raw.githubusercontent.com/Satissss/SquRL/8659dbfa3dba990512f423771f92b81fe2514333/assets/overview.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Satissss/SquRL) · 关联 · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o36"></a>

**[DiagSQL](../projects.md#o36)**

项目

DiagSQL 训练专用模型诊断自然语言转 SQL 时的语义错误。模型结合问题、辅助证据、库表结构和 SQL 执行反馈判断正误，列出错误类型与理由，供 GPT-4o 改写查询。训练时将标签和各项错误的奖励分配给诊断文本中的对应片段，再按错误子类的共现关系调整奖惩。项目分别评测诊断标签准确率和改写前后的查询执行准确率。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/MrBlankness/DiagSQL) · 关联 · [模型训练与数据构建](#model-training)

**同页相关资料**

- [Seq2SQL: Generating Structured Queries from Natural Language Using Reinforcement Learning](#item-p01) · arXiv 2017
- [Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation](#item-p10) · PVLDB 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p10)
- [A Survey on Employing Large Language Models for Text-to-SQL Tasks](#item-p47) · ACM Computing Surveys 2025
- [JudgeSQL: Reasoning over SQL Candidates with Weighted Consensus Tournament](#item-p50) · EMNLP 2026
- [ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement](#item-p116) · KDD 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p116)
- [SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL](#item-p130) · ACL 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p130)
- [Next-Generation Database Interfaces: A Survey of LLM-Based Text-to-SQL](#item-p133) · TKDE 2025
- [XiYan-SQL](#item-o03)
- [Awesome Text2SQL](#item-w16)
- [Awesome-LLM-based-Text2SQL](#item-w17)

[↑ 返回主题导航](#top)

<a id="candidate-search"></a>

## 查询搜索与候选选择 · Query Search & Candidate Selection

如何探索多条查询路径，并依据评分或执行结果选出候选 SQL？

<a id="item-p25"></a>

**[Alpha-SQL: Zero-Shot Text-to-SQL using Monte Carlo Tree Search](../papers.md#p25)**

**ICML 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p25) · Paper

Alpha-SQL 用蒙特卡洛树搜索构造 SQL。语言模型在每个中间状态提出选表、定位字段值、生成或修订查询等动作，形成多条候选路径。系统比较候选 SQL 的执行结果，用结果一致性为搜索提供反馈，并从候选中选出最终查询。

[![Alpha-SQL: Zero-Shot Text-to-SQL using Monte Carlo Tree Search · 图 3](../../assets/papers/P25_fig3.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/li25dt/li25dt.pdf#page=4)

> **读图**　图 3 左侧的模型提出下一步动作，中部搜索树扩展候选路径，右侧才根据执行结果的一致性选出查询。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/li25dt.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/Alpha-SQL) · 主主题 · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p50"></a>

**[JudgeSQL: Reasoning over SQL Candidates with Weighted Consensus Tournament](../papers.md#p50)**

**EMNLP 2026** · Paper

同一问题生成多条 SQL 后，出现次数最多的结果也可能答错。JudgeSQL 按执行结果分组，每组抽一条代表查询，由经过推理蒸馏和强化学习的评判模型结合问题、模式和返回结果进行双向两两比较。系统将各组胜场数乘以组内候选数，返回得分最高组的代表 SQL。

[![JudgeSQL: Reasoning over SQL Candidates with Weighted Consensus Tournament · 图 2](../../assets/papers/P50_fig2.png)](https://aclanthology.org/2026.emnlp-main.1880.pdf#page=4)

> **读图**　图 2 先把同一结果的候选合并，每组只派一条查询参与比较。组内候选数在最后计算加权胜场时才起作用。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1880/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Jiayuan-Bai/JudgeSQL) · 主主题 · [查询搜索与候选选择](#candidate-search) · [模型训练与数据构建](#model-training)

---

<a id="item-p88"></a>

**[CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL](../papers.md#p88)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p88) · Paper

CHASE-SQL 先从数据库检索与问题相关的取值，再分别按子问题分解、查询执行计划和按题合成的示例生成候选 SQL。修复模块根据执行反馈改写候选，训练过的选择模型逐对判断哪条更符合问题，再汇总比较结果。作者在 BIRD 开发集上对照了这种选择方式与按执行结果投票的差异。

[![CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL · 图 1](../../assets/papers/P88_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/974ff7b5bf08dbf9400b5d599a39c77f-Paper-Conference.pdf#page=3)

> **读图**　图 1　三条生成路径共用检索到的取值。修复模块处理候选的执行问题，选择器比较修订后的 SQL，给出最终查询。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/974ff7b5bf08dbf9400b5d599a39c77f-Abstract-Conference.html) · 主主题 · [查询搜索与候选选择](#candidate-search) · [复杂查询分解与构造](#complex-sql)

---

<a id="item-p89"></a>

**[DPC: Training-Free Text-to-SQL Candidate Selection via Dual-Paradigm Consistency](../papers.md#p89)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p89) · Paper

DPC 先在原库执行候选 SQL，按结果分组，从主要分歧中选出一对候选。智能体裁剪表结构并生成能暴露两条查询逻辑差异的测试数据，再独立编写 Python 代码解题。系统在同一小库上比较 SQL 和 Python 的输出，据此选择候选。作者在 BIRD 和 Spider 上比较了它与投票等选择方法。

[![DPC: Training-Free Text-to-SQL Candidate Selection via Dual-Paradigm Consistency · 图 2](../../assets/papers/P89_fig2.png)](https://aclanthology.org/2026.acl-long.313.pdf#page=4)

> **读图**　图 2　先从执行结果不同的候选组中选出代表，再构造区分两者的小库。SQL 与 Python 分别运行，输出经归一化和匹配后用于评分。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.313/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DPC) · 主主题 · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p114"></a>

**[LEAF-SQL: Level-Wise Exploration with Adaptive Fine-Graining for Text-to-SQL Skeleton Prediction](../papers.md#p114)**

**ICDE 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p114) · Paper

同一个问题可能通过分组连接或嵌套查询回答，过早确定查询结构会排除其他解法。LEAF-SQL 从顶层子句开始，逐步补充嵌套结构、占位符和连接条件。若某个分支的细化方案全部未通过评估，系统保留上一级骨架，最后根据候选 SQL 的执行结果投票。

[![LEAF-SQL: Level-Wise Exploration with Adaptive Fine-Graining for Text-to-SQL Skeleton Prediction · 图 4](../../assets/papers/P114_fig4.png)](https://arxiv.org/pdf/2605.09295#page=4)

> **读图**　图 4　数据库结构与问题进入分层搜索，多个骨架分别生成完整查询，最后按相同执行结果分组选出 SQL。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65706.2026.00181) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Atlamtiz/LEAF-SQL) · 主主题 · [查询搜索与候选选择](#candidate-search) · [复杂查询分解与构造](#complex-sql) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-o03"></a>

**[XiYan-SQL](../projects.md#o03)**

项目

XiYan-SQL 先检索与问题相关的列和值，用 M-Schema 表示筛选后的表结构。多路生成器分别依靠微调学到的语法偏好和检索到的示例生成 SQL。检索示例时，系统把同类实体替换成统一标记，避免地名等词掩盖问题结构。模型依据执行结果或报错修订各条候选，再由专门微调的选择器比较不同结果对应的 SQL。

[![XiYan-SQL · 核心图](../../assets/projects/O03.png)](https://raw.githubusercontent.com/XGenerationLab/XiYan-SQL/603dedac706d57ece47bc30d02f90744a537b6a0/XiYan-SQL%E4%B8%AD%E6%96%87%E7%89%88.pdf#page=3)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/XGenerationLab/XiYan-SQL) · 主主题 · [查询搜索与候选选择](#candidate-search) · [模型训练与数据构建](#model-training) · [SQL 生成与约束解码](#text-to-sql)

---

<a id="item-p54"></a>

**[ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration](../papers.md#p54)**

**arXiv 2025** · Paper

面对包含大量相似表和嵌套字段的数据库，ReFoRCE 先合并相似表的结构说明，必要时再筛选相关表。模型并行生成多条 SQL，依据执行反馈修正后对结果投票。若最高票并列，智能体才额外查询字段的类型和取值，再生成候选并投票决定答案。

[![ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration · 图 1](../../assets/papers/P54_fig1.png)](https://arxiv.org/pdf/2502.00675#page=2)

> **读图**　图 1 的港口例子中，首轮投票未能选出答案。系统随后检查列值，修正候选并重新投票，额外探查由平票触发。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2502.00675) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Snowflake-Labs/ReFoRCE) · 关联 · [查询搜索与候选选择](#candidate-search)

---

<a id="item-p94"></a>

**[DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework](../papers.md#p94)**

**SIGMOD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p94) · Paper

DeepEye-SQL 先根据问题筛选表、连接路径和取值，再用不同策略生成多条 SQL。系统逐项检查语法、逻辑和结果质量，将错误反馈给生成器修订。最后按执行结果分组，低置信度时再比较候选之间的分歧。作者在 BIRD 和 Spider 上分析了各模块的作用及仍未解决的错误。

[![DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework · 图 3](../../assets/papers/P94_fig3.png)](https://arxiv.org/pdf/2510.17586#page=5)

> **读图**　图 3　四个区域依次展示语义匹配、多路生成、工具检查和选择。检查失败的查询进入修订循环，执行结果的分组影响最终裁决。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3802035) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DeepEye-SQL) · 关联 · [查询搜索与候选选择](#candidate-search)

**同页相关资料**

- [PICARD: Parsing Incrementally for Constrained Auto-Regressive Decoding from Language Models](#item-p06) · EMNLP 2021
- [MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL](#item-p31) · ICML 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p31)
- [OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision](#item-p39) · PVLDB 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p39)
- [STaR-SQL: Self-Taught Reasoner for Text-to-SQL](#item-p40) · ACL 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p40)
- [CHESS: Contextual Harnessing for Efficient SQL Synthesis](#item-p55) · arXiv 2024
- [CAPER: Clause-Aligned Process Supervision for Text-to-SQL](#item-p65) · arXiv 2026
- [MSI-SQL: Unleashing Data Potential of Large Language Models for Text-to-SQL via Multi-Task Self-Iterative Generation](#item-p73) · Findings of EMNLP 2026
- [MARS-SQL](#item-o16)
- [APEX-SQL](#item-o26)

[↑ 返回主题导航](#top)
