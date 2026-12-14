<a id="top"></a>

# CCF A 类论文 · CCF A Papers

[首页](../README.zh-CN.md#library) · [全部论文](papers.md) · 共 78 篇

[2026](#year-2026) · [2025](#year-2025) · [2024](#year-2024) · [2023](#year-2023) · [2022](#year-2022) · [2021](#year-2021) · [2020](#year-2020)

各年份均按 [CCF 第七版目录（2026 年）](https://www.ccf.org.cn/Academic_Evaluation/By_category/2026-03-31/870181.shtml) 筛选 A 类会议长文。同一年内按会议和标题排序。

本页将 PVLDB 和 PACMMOD（SIGMOD）分别归入 VLDB 和 SIGMOD，并收录自 2022 年起进入 [NeurIPS 主论文集](https://proceedings.neurips.cc/) 的数据集与评测长文。

<a id="year-2026"></a>

## 2026

<a id="p89"></a>

**[DPC: Training-Free Text-to-SQL Candidate Selection via Dual-Paradigm Consistency](https://aclanthology.org/2026.acl-long.313/)**

ACL 2026 · Paper

DPC 先在原库执行候选 SQL，按结果分组，从主要分歧中选出一对候选。智能体裁剪表结构并生成能暴露两条查询逻辑差异的测试数据，再独立编写 Python 代码解题。系统在同一小库上比较 SQL 和 Python 的输出，据此选择候选。作者在 BIRD 和 Spider 上比较了它与投票等选择方法。

[![DPC: Training-Free Text-to-SQL Candidate Selection via Dual-Paradigm Consistency · 图 2](../assets/papers/P89_fig2.png)](https://aclanthology.org/2026.acl-long.313.pdf#page=4)

> **读图**　图 2　先从执行结果不同的候选组中选出代表，再构造区分两者的小库。SQL 与 Python 分别运行，输出经归一化和匹配后用于评分。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.313/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DPC) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p35"></a>

**[GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL](https://aclanthology.org/2026.acl-long.837/)**

ACL 2026 · Paper

一条能运行的 SQL 也可能把筛选已有平均分误写成重新计算平均分。GBV-SQL 将问题拆解后生成查询，再把 SQL 反译成自然语言，逐项对照用户原意。验证器结合执行结果在初稿和修订稿中择一，检查器再修复格式与执行错误。作者还审查了 Spider 和 BIRD 中的问题、标准 SQL 和数据库错误对评分的影响。

[![GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL · 图 2](../assets/papers/P35_fig2.png)](https://aclanthology.org/2026.acl-long.837.pdf#page=2)

> **读图**　图 2 把反译后的语义比较放在执行检查之前。前一步决定保留哪份草稿，后一步处理格式或执行问题。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.837/) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p30"></a>

**[MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training](https://aclanthology.org/2026.acl-long.1563/)**

ACL 2026 · Paper

多轮查询中，一条能执行的 SQL 也可能漏掉用户在前几轮指定的条件。MTSQL-R1 先用模型自己生成并答对的轨迹做监督微调，再用过程和结果奖励训练模型。模型执行候选查询，检查返回结果，再对照历史实体与条件核验，发现冲突就修改并重新执行，最后提交本轮 SQL。

[![MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training · 图 2](../assets/papers/P30_fig2.png)](https://aclanthology.org/2026.acl-long.1563.pdf#page=3)

> **读图**　图 2 中间的对话展示了两种反馈。数据库报错帮助纠正字段名，对话记忆则用于检查修改后是否仍满足前文要求。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1563/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/taichengguo/MTSQL-R1) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p27"></a>

**[QBridge: Bridging Natural Language and SQL via Gold Query Rewriting](https://aclanthology.org/2026.acl-long.402/)**

ACL 2026 · Paper

QBridge 在用户问题和 SQL 之间加入一种称为 Gold Query 的结构化改写。训练时，教师模型根据参考 SQL 构造并验证改写，再训练小模型从用户问题生成这种表示。推理时，系统先核查改写，再生成 SQL，并结合执行反馈和语义一致性检查修订查询。

[![QBridge: Bridging Natural Language and SQL via Gold Query Rewriting · 图 1](../assets/papers/P27_fig1.png)](https://aclanthology.org/2026.acl-long.402.pdf#page=4)

> **读图**　图 1 上半部用参考 SQL 训练改写器。下半部展示上线后的路径，系统会先检查改写，再据此生成查询。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.402/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p37"></a>

**[ROSE: An Intent-Centered Evaluation Metric for NL2SQL](https://aclanthology.org/2026.acl-long.257/)**

ACL 2026 · Paper

预测 SQL 与参考 SQL 的执行结果可能碰巧一致，也可能因问题有多种合理解释而不同。ROSE 在结果不同时先让模型独立判断预测查询能否回答问题，再用参考查询质疑获认可的答案。结果相同时直接进入质疑环节。它给出二元评分，还能标记疑似参考查询错误和问题歧义。

[![ROSE: An Intent-Centered Evaluation Metric for NL2SQL · 图 1](../assets/papers/P37_fig1.png)](https://aclanthology.org/2026.acl-long.257.pdf#page=4)

> **读图**　图 1 的红线先独立判断预测查询，再用参考查询质疑判断。蓝线对应执行结果相同的情形，仍要经过质疑环节。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.257/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/CedricPei/ROSE) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p28"></a>

**[SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes](https://aclanthology.org/2026.acl-long.116/)**

ACL 2026 · Paper

仅看表结构，模型很难判断问题中的名称对应哪一列、库里如何拼写。SDE-SQL 先执行辅助 SQL，分别试查目标列和单个条件，再检查多条件组合，依据返回数据生成查询。若查询能执行却返回空集，模型会拆开子查询定位问题，再试查替代条件并修订 SQL。

[![SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes · 图 1](../assets/papers/P28_fig1.png)](https://aclanthology.org/2026.acl-long.116.pdf#page=2)

> **读图**　图 1 的两轮辅助查询先核实单项条件，再检查组合条件。执行状态决定接下来要修复报错还是排查空结果。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.116/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Lancelot-Xie/SDE-SQL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p29"></a>

**[SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL](https://aclanthology.org/2026.acl-long.1677/)**

ACL 2026 · Paper

当问题中的名称与库内取值不同，或连接多个表时遇到同名列，SQL-TRAIL 会先执行试探性查询，再根据返回值或报错修改 SQL。作者用教师模型的多轮示范训练小模型调用数据库，再用强化学习同时奖励最终执行结果正确和在题目难度允许的轮次内完成查询。

[![SQL-Trail: Multi-Turn Reinforcement Learning with Interleaved Feedback for Text-to-SQL · 图 2](../assets/papers/P29_fig2.png)](https://aclanthology.org/2026.acl-long.1677.pdf#page=4)

> **读图**　图 2 的例子先查询部门名称，随后遇到同名列报错。模型据此修正连接时的列引用，下方给出学习这些操作的训练过程。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1677/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p78"></a>

**[UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data](https://aclanthology.org/2026.acl-long.1556/)**

ACL 2026 · Paper

UniDataBench 从行业报告提取分析结论，合成保留相应趋势的跨来源数据，评测智能体能否重新发现这些趋势并写出分析摘要。配套的 ReActInsight 根据字段名称、类型和样例值寻找数据间的连接关系，把业务目标拆成子问题。它在沙箱中执行和修正 SQL 或 Python 代码，再依据图表和计算结果汇总发现。

[![UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data · 图 3](../assets/papers/P78_fig3.png)](https://aclanthology.org/2026.acl-long.1556.pdf#page=6)

> **读图**　图 3 用销售下滑展示分析顺序。先定位跨来源关联，再分解问题、执行代码，最后把计算结果和图表写入结论。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1556/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [UniDataBench](benchmarks.md#b21)

---

<a id="p114"></a>

**[LEAF-SQL: Level-Wise Exploration with Adaptive Fine-Graining for Text-to-SQL Skeleton Prediction](https://doi.org/10.1109/ICDE65706.2026.00181)**

ICDE 2026 · Paper

同一个问题可能通过分组连接或嵌套查询回答，过早确定查询结构会排除其他解法。LEAF-SQL 从顶层子句开始，逐步补充嵌套结构、占位符和连接条件。若某个分支的细化方案全部未通过评估，系统保留上一级骨架，最后根据候选 SQL 的执行结果投票。

[![LEAF-SQL: Level-Wise Exploration with Adaptive Fine-Graining for Text-to-SQL Skeleton Prediction · 图 4](../assets/papers/P114_fig4.png)](https://arxiv.org/pdf/2605.09295#page=4)

> **读图**　图 4　数据库结构与问题进入分层搜索，多个骨架分别生成完整查询，最后按相同执行结果分组选出 SQL。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65706.2026.00181) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Atlamtiz/LEAF-SQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p14"></a>

**[BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html)**

ICLR 2026 · Paper

BIRD-INTERACT 评测系统能否通过对话澄清含糊的数据库请求，并在执行失败后修正操作。环境由数据库、知识库和用户模拟器组成，涵盖查询以及会改变数据库状态的增删改任务。作者分别测试按指定协议交互和在预算内自主选择动作两种设置。

[![BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions · 图 3](../assets/papers/P14_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/496b549556509bbb9770bf9d335c5800-Paper-Conference.pdf#page=6)

> **读图**　图 3 中两种模式共享数据库和用户模拟器。区别在于由协议规定交互阶段，还是由智能体在预算内选择动作。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [BIRD-INTERACT](benchmarks.md#b07)

---

<a id="p110"></a>

**[DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aad9770292214981177c694368fae6e2-Abstract-Conference.html)**

ICLR 2026 · Paper

DAComp 将企业数据工作拆成四类独立任务。智能体根据需求编写设计说明，按规格建立或修改相互依赖的 SQL 文件，或从业务数据出发撰写分析报告。实现与变更任务在 DuckDB 中运行并对照参考结果，设计与分析任务按分层评分细则评阅。

[![DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle · 图 1](../assets/papers/P110_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/aad9770292214981177c694368fae6e2-Paper-Conference.pdf#page=2)

> **读图**　图 1　以识别长期停滞的销售机会为例，图中依次给出设计文档、SQL 依赖图、需求变更和分析报告四种交付物。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aad9770292214981177c694368fae6e2-Abstract-Conference.html) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md)

---

<a id="p120"></a>

**[KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html)**

ICLR 2026 · Paper

KramaBench 从六个领域的 24 个数据源收集约 1,700 份文件，设计了 104 道需要跨文件查找、清洗、整合和分析的题目。研究者为每题独立复现解法，从参考流程中提取必要操作，再把这些操作改写成可单独作答的子题。评测分别检查最终答案、生成流程对必要操作的覆盖率，以及给定子题时的实现能力，并对比自行找文件与直接提供相关文件两种条件。

[![KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes · 图 3](../assets/papers/P120_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7132f7446c0d61726c523a1af7a6a74-Paper-Conference.pdf#page=5)

> **读图**　图 3　完整任务的答案与参考答案比对，生成流程按必要操作的覆盖率评价。将这些操作拆成独立子题再测，可以检查系统能否实现指定步骤。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/Kramabench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p123"></a>

**[Scaling Generalist Data-Analytic Agents](https://proceedings.iclr.cc/paper_files/paper/2026/hash/193cfa5ed44972ebcdac6d8516535b9c-Abstract-Conference.html)**

ICLR 2026 · Paper

DataMind 从电子表格和数据库中提取字段与样本行，把前一项任务的输出用作下一项的输入，生成多步分析问题。模型为每道题生成多条调用 Python 或 SQL 的分析轨迹，依据答案一致性和执行格式筛选训练样本。训练初期侧重模仿示范，随后逐渐提高强化学习的权重，让智能体根据代码运行结果探索其他解法。

[![Scaling Generalist Data-Analytic Agents · 图 2](../assets/papers/P123_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/193cfa5ed44972ebcdac6d8516535b9c-Paper-Conference.pdf#page=3)

> **读图**　图 2　上半部分把表格转为多步问题，并筛选带有执行反馈的示范轨迹。下半部分展示智能体如何与解释器交互，同时接受专家示范和奖励信号的指导。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/193cfa5ed44972ebcdac6d8516535b9c-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/zjunlp/DataMind) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p111"></a>

**[SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification](https://proceedings.iclr.cc/paper_files/paper/2026/hash/70e692da44c19710386648694e2b899b-Abstract-Conference.html)**

ICLR 2026 · Paper

两条 SQL 在同一份数据上返回相同结果，换一份数据就可能出现差异。SpotIt 逐步扩大数据库规模上限，用约束求解寻找使两条查询产生不同结果的实例，再实际运行查询排除虚假反例。若未找到反例，验证结论只适用于给定边界和支持的 SQL 语义。

[![SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification · 图 3](../assets/papers/P111_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/70e692da44c19710386648694e2b899b-Paper-Conference.pdf#page=6)

> **读图**　图 3　预测查询与参考查询进入有界验证器。找到候选反例后重新执行两条查询，只有结果确实不同才判为有效反例。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/70e692da44c19710386648694e2b899b-Abstract-Conference.html) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p32"></a>

**[Beyond Static Pipelines: Learning Dynamic Workflows for Text-to-SQL](https://proceedings.mlr.press/v306/wang26eg.html)**

ICML 2026 · Paper

SquRL 针对固定 Text-to-SQL 工作流难以同时适应简单、复杂及分布外问题的限制，训练模型在推理时从候选方法组件中动态构建工作流。作者设计规则奖励，并在每轮训练中随机屏蔽部分候选组件，鼓励模型探索不同组合，同时利用伪奖励提高训练效率。实验比较动态构建与固定工作流在常规、复杂和分布外问题上的表现。

[![Beyond Static Pipelines: Learning Dynamic Workflows for Text-to-SQL · 图 2](../assets/papers/P32_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/wang26eg/wang26eg.pdf#page=5)

> **读图**　图 2 上方以固定流程为参照。下方的策略可以为不同问题选用不同组件，因此简单问题可以省去部分计算步骤。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/wang26eg.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/LLM-Cube/SquRL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p125"></a>

**[CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks?](https://proceedings.mlr.press/v306/zhang26ar.html)**

ICML 2026 · Paper

CoDA-Bench 根据 Kaggle 数据集在分析笔记中共同出现的频率，把主题相近的文件放进同一目录环境。研究者从可复现的计算结果反推问题，记录所需文件和参考答案，经模型试答和人工复核后保留 1,009 道题。智能体只收到分析目标，需要在 Linux 沙箱中探索目录并编程作答，评测分别核对所用文件集合和最终答案。

[![CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks? · 图 1](../assets/papers/P125_fig1.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26ar/zhang26ar.pdf#page=1)

> **读图**　图 1　上方对比代码任务与数据分析任务。下方示例要求先在混杂文件中找到相关表，再将 GDP 数值与国家名整合后计算答案。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/zhang26ar.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/CoDA-Bench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p122"></a>

**[DeepAnalyze: Agentic Large Language Models for Autonomous Data Science](https://proceedings.mlr.press/v306/zhang26aq.html)**

ICML 2026 · Paper

DeepAnalyze 研究如何让模型从原始文件出发，自行安排数据探索、建模和报告撰写。作者先用合成推理轨迹分别训练结构化数据理解、推理和编程，再用多轮环境交互轨迹和强化学习训练这些能力的组合。模型生成 Python 代码后，环境把执行结果传回，模型据此选择下一步操作，直至给出答案或分析报告。

[![DeepAnalyze: Agentic Large Language Models for Autonomous Data Science · 图 2](../assets/papers/P122_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26aq/zhang26aq.pdf#page=3)

> **读图**　图 2　左侧展示两类合成轨迹如何分别支持单项能力微调和多能力强化训练。右侧以读取 CSV 为例，模型执行代码查看样本行，再根据字段和返回值决定后续分析。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/zhang26aq.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/DeepAnalyze) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

配套实现 [DeepAnalyze](projects.md#o22)

---

<a id="p31"></a>

**[MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL](https://proceedings.mlr.press/v306/yang26dh.html)**

ICML 2026 · Paper

面对涉及多表连接和子查询的问题，MARS-SQL 用三个智能体分担表列筛选、SQL 生成和候选验证。生成智能体通过多轮强化学习，学会执行中间查询并依据返回值或错误调整下一步。验证智能体读入问题和完整交互轨迹，按判为正确的平均概率排序，返回得分最高的轨迹中的 SQL。

[![MARS-SQL: A Multi-Agent Reinforcement Learning Framework For Text-To-SQL · 图 2](../assets/papers/P31_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/yang26dh/yang26dh.pdf#page=3)

> **读图**　图 2 中，生成智能体与数据库的多轮交互形成多条轨迹。验证智能体比较完整轨迹，再从得分最高的一条取出 SQL。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/yang26dh.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/YangHaolin0526/MARS-SQL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

配套实现 [MARS-SQL](projects.md#o16)

---

<a id="p69"></a>

**[Be CARE-ful with Text-to-SQL Benchmarks](https://neurips.cc/virtual/2026/poster/139633)**

NeurIPS 2026 · Paper

数据库智能体即使返回了正确结果，也可能忽略并发修改、超越权限、破坏业务规则或占用过多资源。CAREFUL 在可复现的数据库环境中设置这四类任务，记录用户、智能体与数据库之间的完整交互。评测器检查操作结果、数据库状态、运行时间和后续核验回答，分别报告全部要求都满足的任务比例和可获部分分数的综合得分。

[![Be CARE-ful with Text-to-SQL Benchmarks · 图 1](../assets/papers/P69_fig1.png)](https://neurips.cc/virtual/2026/poster/139633)

> **读图**　图 1 上半部对照已有评测的覆盖范围。下半部沿整段交互检查约束，再分别统计完全通过的任务和只满足部分要求的任务。

[![](../assets/icons/file.svg) 论文原文](https://neurips.cc/virtual/2026/poster/139633) · [![](../assets/icons/github.svg) 官方代码](https://github.com/haonanw98/careful-bench) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [CAREFUL](benchmarks.md#b15)

---

<a id="p66"></a>

**[DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping](https://neurips.cc/virtual/2026/poster/155455)**

NeurIPS 2026 · Paper

训练 SQL 诊断模型时，给整段回答同一个奖励可能让正确判断和错误理由一起得到强化。DiagSQL 把回答拆成格式、正误标签、错误类型与理由等片段，分别给对应词元分配奖励，并根据错误共现关系调整评分。验证器输出结构化诊断，供上游模型修订 SQL。

[![DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping · 图 3](../assets/papers/P66_fig3.png)](https://neurips.cc/virtual/2026/poster/155455)

> **读图**　图 3 左侧展示验证器怎样把诊断结果交还生成器。右侧将标签、错误类别和理由分别打分，避免正确的标签掩盖错误的解释。

[![](../assets/icons/file.svg) 论文原文](https://neurips.cc/virtual/2026/poster/155455) · [![](../assets/icons/github.svg) 官方代码](https://github.com/MrBlankness/DiagSQL) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

配套实现 [DiagSQL](projects.md#o36)

---

<a id="p76"></a>

**[APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL](https://doi.org/10.1145/3770855.3818075)**

KDD 2026 · Paper

表名和字段说明难以确定实际存储格式时，APEX-SQL 先把问题写成逻辑计划，筛出候选字段并并行试查，核实列的作用和跨表连接关系。生成查询时，系统按计划涉及的操作检索检查事项，例如排序前检查空值。智能体根据试查结果调整计划、生成候选并确认 SQL。

[![APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL · 图 2](../assets/papers/P76_fig2.png)](https://arxiv.org/pdf/2602.16720#page=4)

> **读图**　图 2 上半部用逻辑计划指导表列探查，下半部根据具体操作检索编写提示，再用试查证据核对最终 SQL。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818075) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Tencent/APEX-SQL-Project) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

配套实现 [APEX-SQL](projects.md#o26)

---

<a id="p116"></a>

**[ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement](https://doi.org/10.1145/3770855.3818164)**

KDD 2026 · Paper

直接让模型重写 SQL 有时会把正确查询改错。ErrorLLM 将问题和表列关系建图，把查询解析为语法树，用合成错误训练检测器，再结合静态检查定位错误节点。系统提取相关子树、表列和示例，按优先级修复，未检出错误时保留原查询。

[![ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement · 图 2](../assets/papers/P116_fig2.png)](https://arxiv.org/pdf/2603.03742#page=4)

> **读图**　图 2　左侧用合成样例训练错误标记。右侧示例将 2010 年新加坡大奖赛拆为年份和赛事名称两个条件，并补入按名次排序的子句。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818164) · [![](../assets/icons/github.svg) 官方代码](https://github.com/DEEP-PolyU/ErrorLLM) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p124"></a>

**[EvoDS: Self-Evolving Autonomous Data Science Agent with Skill Learning and Context Management](https://doi.org/10.1145/3770855.3818002)**

KDD 2026 · Paper

数据科学任务反复涉及清洗、特征构造和建模，长时间运行还会积累大量日志。EvoDS 让专门的智能体在缺少工具时生成代码，执行并验证输出，先缓存有效技能，再将反复合成的同名技能加入常用工具。各智能体按任务目标汇报结果或失败原因，调度智能体通过强化学习决定何时压缩历史、如何安排下一步。

[![EvoDS: Self-Evolving Autonomous Data Science Agent with Skill Learning and Context Management · 图 1](../assets/papers/P124_fig1.png)](https://arxiv.org/pdf/2606.03841#page=4)

> **读图**　图 1　左侧展示任务分派与执行循环，中间展示技能验证、缓存与两级上下文压缩。右侧展示如何用监督微调和强化学习联合训练调度与执行角色。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818002) · [![](../assets/icons/github.svg) 官方代码](https://github.com/usail-hkust/EvoDS) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p132"></a>

**[Benchmarking Text-to-SQL under Role-Based Access Control](https://doi.org/10.1145/3837098)**

PACMMOD 2026 · SIGMOD 2027 · Paper

同一个问题交给不同岗位的用户，有人可以查询，有人应被拒绝。研究者依据数据库结构生成角色和权限，经人工复核后，将每道题与各角色配对，解析参考 SQL 涉及的表、列和操作来确定授权状态。评测分别检查查询结果、权限违规和误拒，并比较向模型展示全部库结构与仅展示授权部分的差异。

[![Benchmarking Text-to-SQL under Role-Based Access Control · 图 1](../assets/papers/P132_fig1.png)](https://arxiv.org/pdf/2607.22115#page=3)

> **读图**　图 1　左侧从数据库结构生成角色和策略，并依据参考 SQL 为角色与问题的组合标注授权状态。右侧收集模型的查询或拒绝响应，分开统计执行正确性与权限合规性。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3837098) · [![](../assets/icons/github.svg) 官方代码](https://github.com/2020dfff/RBAC-Text2SQL-Benchmark) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p19"></a>

**[Comparison and Analysis of Value Linking in Text-to-SQL Systems [Experiments & Analysis]](https://doi.org/10.1145/3802029)**

PACMMOD (SIGMOD) 2026 · Paper

值链接解决的问题是把用户说的值对应到数据库中实际存储的值。作者按引用识别、值检索和过滤等步骤比较现有方法，并构建 VLD-Bench，用 18 类词法或语义差异检验模型在表达变化后能否找到正确取值并生成 SQL。

[![Comparison and Analysis of Value Linking in Text-to-SQL Systems [Experiments & Analysis] · 图 1](../assets/papers/P19_fig1.png)](https://darelab.athenarc.gr/assets/pdf/value_linking.pdf#page=5)

> **读图**　图 1 把识别问题中的取值、查找库内候选和过滤候选分开。虚线框中的索引构建和候选过滤是可选步骤。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3802029) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

提出评测 [VLD-Bench](benchmarks.md#b11)

---

<a id="p94"></a>

**[DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework](https://doi.org/10.1145/3802035)**

SIGMOD 2026 · Paper

DeepEye-SQL 先根据问题筛选表、连接路径和取值，再用不同策略生成多条 SQL。系统逐项检查语法、逻辑和结果质量，将错误反馈给生成器修订。最后按执行结果分组，低置信度时再比较候选之间的分歧。作者在 BIRD 和 Spider 上分析了各模块的作用及仍未解决的错误。

[![DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework · 图 3](../assets/papers/P94_fig3.png)](https://arxiv.org/pdf/2510.17586#page=5)

> **读图**　图 3　四个区域依次展示语义匹配、多路生成、工具检查和选择。检查失败的查询进入修订循环，执行结果的分组影响最终裁决。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3802035) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DeepEye-SQL) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p87"></a>

**[DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning](https://doi.org/10.1145/3786640)**

SIGMOD 2026 · Paper

用户说的业务术语可能与数据库中的字段名或编码不同。DIVER 把问题拆成子句，逐轮调用工具查询表结构和实际取值，把推测与查到的事实分开记录。它将核实后的字段、取值和计算规则整理成长短两种提示，供下游模型生成 SQL。作者在 BIRD 等数据集上比较了不同提示和模型的执行准确率。

[![DIVER: A Robust Text-to-SQL System with Dynamic Interactive Value Linking and Evidence Reasoning · 图 5](../assets/papers/P87_fig5.png)](https://arxiv.org/pdf/2602.12064#page=4)

> **读图**　图 5　问题先拆成子句，查找助手依据工具反馈决定下一次探查。证据助手汇总已核实的事实，生成适配下游模型的提示。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3786640) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p92"></a>

**[ST-Raptor: LLM-Powered Semi-Structured Table Question Answering](https://doi.org/10.1145/3769829)**

SIGMOD 2026 · Paper

面对多层表头或跨行跨列的表格，直接转成关系表可能丢失单元格的上下文。ST-Raptor 把表头与数据之间的层级关系编码成树，将问题拆成可执行的树操作，再从相关单元格生成答案。验证器检查执行过程，并尝试从答案反向重建问题，判断结果是否可靠。

[![ST-Raptor: LLM-Powered Semi-Structured Table Question Answering · 图 3](../assets/papers/P92_fig3.png)](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/SIGMOD26-TQA.pdf#page=9)

> **读图**　图 3　上半部分将表格布局转成树。下半部分把子问题转成操作序列，检索子表并汇总答案，右侧验证器再检查操作和结果。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3769829) · [![](../assets/icons/github.svg) 官方代码](https://github.com/weAIDB/ST-Raptor) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p39"></a>

**[OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision](https://doi.org/10.14778/3801059.3801074)**

PVLDB 2026 · Paper

只有问题和标准 SQL 的训练样本，难以教会模型如何筛选字段和比较候选查询。OpenSQL 从这些样本合成表列选择、不同 SQL 写法和候选比较的训练数据。推理时，模型先筛表再细查字段，按公用表表达式、子查询和普通查询等写法生成候选，逐对检查子句和语义，选出最终 SQL。

[![OpenSQL: Data-Efficient Text-to-SQL for Open-Source LLMs via Synthesized Intermediate Supervision · 图 1](../assets/papers/P39_fig1.png)](https://www.vldb.org/pvldb/vol19/p1628-li.pdf#page=3)

> **读图**　图 1 上方把多种 SQL 写法送入两两比较，下方标明各环节的训练样本来源。两部分对照可看出比较器怎样获得监督信号。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3801059.3801074) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/OpenSQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p90"></a>

**[Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards](https://doi.org/10.14778/3796195.3796206)**

PVLDB 2026 · Paper

作者请 SQL 专家复核 BIRD Mini-Dev 和 Spider 2.0-Snow 的问题、数据库与参考查询，并在 BIRD 开发集的一个子集上修订标注。对同一批智能体重新评分后，部分系统的相对排名发生变化。论文还提出 SAR-Agent，让智能体执行核验查询、生成诊断报告，再由人工判断和修订有争议的样例。

[![Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards · 图 4](../assets/papers/P90_fig4.png)](https://www.vldb.org/pvldb/vol19/p931-jin.pdf#page=4)

> **读图**　图 4　SAR-Agent 以查询结果支持诊断。专家复查争议样例，标注员修订后重新提交检查，直到得到确认。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3796195.3796206) · [![](../assets/icons/github.svg) 官方代码](https://github.com/uiuc-kang-lab/text_to_sql_benchmarks) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回年份导航](#top)

<a id="year-2025"></a>

## 2025

<a id="p17"></a>

**[DCG-SQL: Enhancing In-Context Learning for Text-to-SQL with Deep Contextual Schema Link Graph](https://aclanthology.org/2025.acl-long.748/)**

ACL 2025 · Paper

DCG-SQL 用当前问题和数据库的表列关系来挑选提示示例。模型先筛选相关表列，再把问题词与表列之间的联系表示为图。图编码器从样例库检索结构相近的示例，语言模型结合示例、用户问题和目标库结构生成 SQL。

[![DCG-SQL: Enhancing In-Context Learning for Text-to-SQL with Deep Contextual Schema Link Graph · 图 1](../assets/papers/P17_fig1.png)](https://aclanthology.org/2025.acl-long.748.pdf#page=3)

> **读图**　图 1 先删去无关表列，再把词语与保留字段之间的联系编码成图。检索器用这张图找示例，生成器据此写查询。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.748/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/jjklle/DCG-SQL) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p121"></a>

**[nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow](https://aclanthology.org/2025.acl-long.960/)**

ACL 2025 · Paper

用户想按产品统计投诉量并绘制柱状图时，产品名和投诉记录可能分属两张表。nvAgent 先筛选表列、解释连接关系，再用可视化查询语言（VQL）搭出图表和查询骨架，填入字段、连接条件与分组规则。验证智能体将 VQL 转为 Python 执行，出错时把信息交回规划智能体修改 VQL，成功后输出图表。

[![nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow · 图 2](../assets/papers/P121_fig2.png)](https://aclanthology.org/2025.acl-long.960.pdf#page=3)

> **读图**　图 2　图中按产品统计投诉量。处理智能体根据产品编号关联产品表和投诉表，规划智能体生成柱状图查询，验证智能体执行代码并将错误反馈给规划智能体。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.960/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/geliang0114/nvAgent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p130"></a>

**[SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL](https://aclanthology.org/2025.acl-long.552/)**

ACL 2025 · Paper

当生成的 SQL 选错字段或遗漏筛选步骤时，仅凭最终语句很难定位哪一步出了错。SHARE 用三个小模型依次把 SQL 转为类似 pandas 的操作序列、核对表列引用，再结合问题修正操作逻辑。原生成模型根据修订后的序列重写 SQL，作者在四个跨库查询基准上评测单轮修订的效果。

[![SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL · 图 2](../assets/papers/P130_fig2.png)](https://aclanthology.org/2025.acl-long.552.pdf#page=3)

> **读图**　图 2　左侧展示如何通过回译、掩码与错误扰动构造训练样本。右侧展示三个小模型如何依次展开操作、修正表列与调整逻辑，再把修订后的操作序列反馈给 SQL 生成模型。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.552/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/quge2023/SHARE) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p40"></a>

**[STaR-SQL: Self-Taught Reasoner for Text-to-SQL](https://aclanthology.org/2025.acl-long.1187/)**

ACL 2025 · Paper

为让模型学会把复杂问题拆成查询步骤，STaR-SQL 让模型自行生成推理说明和 SQL，用答案正确的样本微调生成器。对初次生成失败的样本，训练时以参考 SQL 为提示重新生成说明，减少简单问题在训练集中的占比。系统还用正误样本训练验证器，推理时从多个候选中选出得分最高的 SQL。

[![STaR-SQL: Self-Taught Reasoner for Text-to-SQL · 图 2](../assets/papers/P40_fig2.png)](https://aclanthology.org/2025.acl-long.1187.pdf#page=4)

> **读图**　图 2 中，初次失败的样本有两种用途。参考 SQL 可帮助重新生成推理过程，失败记录也可作为验证器的反例。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.1187/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p131"></a>

**[Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning](https://aclanthology.org/2025.acl-long.853/)**

ACL 2025 · Paper

表格问答中，选错一行就可能让后续计算出错。Table-Critic 先由判断智能体逐步检查推理过程，批评智能体按错误类型检索模板并定位首个错误。修订智能体从该步重新推导答案，检查通过后，整理智能体从修改记录中提炼模板供后续问题使用。

[![Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning · 图 1](../assets/papers/P131_fig1.png)](https://aclanthology.org/2025.acl-long.853.pdf#page=2)

> **读图**　图 1　示例中，模型起初选错了球员所在的行。检查和批评智能体定位选行错误，修订智能体重新选择第 2 行并更新答案，下方展示模板树如何增添模板和分支。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.853/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Peiying-Yu/Table-Critic) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p51"></a>

**[DataLab: A Unified Platform for LLM-Powered Business Intelligence](https://doi.org/10.1109/ICDE65448.2025.00326)**

ICDE 2025 · Paper

DataLab 把数据准备、查询、分析和制图放在同一本可编辑的计算笔记本中。平台从历史脚本和数据血缘中提取业务知识，结合企业术语构建知识图谱，供各任务智能体查阅。智能体通过共享缓冲区交换中间结果，按单元格依赖选择上下文，用户可以修改生成的 SQL、Python 代码或图表后继续分析。

[![DataLab: A Unified Platform for LLM-Powered Business Intelligence · 图 1](../assets/papers/P51_fig1.png)](https://arxiv.org/pdf/2412.02205#page=3)

> **读图**　图 1 上层展示不同智能体操作的笔记本，下层说明领域知识、通信和单元格依赖怎样决定它们能读取哪些上下文。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65448.2025.00326) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p115"></a>

**[Grounding Natural Language to SQL Translation with Data-Based Self-Explanations](https://ieeexplore.ieee.org/document/11113103)**

ICDE 2025 · Paper

一条 SQL 即使能运行，也可能答非所问。CycleSQL 依次执行候选查询，追溯产生结果的原始记录，把筛选、连接和聚合条件补入自然语言解释。推断模型据此核对原问题，选择首个通过验证的候选，若均未通过则回退至原首选。

[![Grounding Natural Language to SQL Translation with Data-Based Self-Explanations · 图 3](../assets/papers/P115_fig3.png)](https://arxiv.org/pdf/2411.02948#page=3)

> **读图**　图 3　数据追踪器为结果找到来源，语义增强器补充查询操作。验证器根据解释决定接受当前 SQL 或继续检验下一条。

[![](../assets/icons/file.svg) 论文原文](https://ieeexplore.ieee.org/document/11113103) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Kaimary/CycleSQL) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p88"></a>

**[CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL](https://proceedings.iclr.cc/paper_files/paper/2025/hash/974ff7b5bf08dbf9400b5d599a39c77f-Abstract-Conference.html)**

ICLR 2025 · Paper

CHASE-SQL 先从数据库检索与问题相关的取值，再分别按子问题分解、查询执行计划和按题合成的示例生成候选 SQL。修复模块根据执行反馈改写候选，训练过的选择模型逐对判断哪条更符合问题，再汇总比较结果。作者在 BIRD 开发集上对照了这种选择方式与按执行结果投票的差异。

[![CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL · 图 1](../assets/papers/P88_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/974ff7b5bf08dbf9400b5d599a39c77f-Paper-Conference.pdf#page=3)

> **读图**　图 1　三条生成路径共用检索到的取值。修复模块处理候选的执行问题，选择器比较修订后的 SQL，给出最终查询。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/974ff7b5bf08dbf9400b5d599a39c77f-Abstract-Conference.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p103"></a>

**[DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?](https://proceedings.iclr.cc/paper_files/paper/2025/hash/50e9ad960ae78b741a6b4fea533f2eaf-Abstract-Conference.html)**

ICLR 2025 · Paper

DSBench 收录 466 道数据分析题和 74 项数据建模任务。分析题要求结合题面、图片和电子表格找到答案，建模任务要求从竞赛文件训练模型并提交预测。作者分别按答案正确率和相对于基线及竞赛最佳成绩的表现评价两类任务，保留了跨文件推理和长上下文要求。

[![DSBench: How Far Are Data Science Agents from Becoming Data Science Experts? · 图 1](../assets/papers/P103_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/50e9ad960ae78b741a6b4fea533f2eaf-Paper-Conference.pdf#page=2)

> **读图**　图 1　以选民人数统计为例，智能体要从题面表格查出选区编号，再用代码筛选另一份工作簿中的记录，将计数结果与答案比对。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/50e9ad960ae78b741a6b4fea533f2eaf-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/LiqiangJing/DSBench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p109"></a>

**[InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html)**

ICLR 2025 · Paper

InsightBench 按 ServiceNow 表结构合成业务数据，预先设置诸如工单处理时间逐渐变长的现象。智能体拿到一个分析目标后，自行提出问题、编写代码、绘图并解释结果。评测将逐条发现和最终摘要分别与专家笔记比较。

[![InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation · 图 2](../assets/papers/P109_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/0dfe31d6e703e138d46a7d2fced38b7c-Paper-Conference.pdf#page=4)

> **读图**　图 2　从工单表出发，研究者用斜率控制处理时长的变化，再记录每一步的问题、图表、解释以及是否发现了预设趋势。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ServiceNow/insight-bench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p129"></a>

**[ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL](https://proceedings.iclr.cc/paper_files/paper/2025/hash/212b143b5a5d6b88feb0fb1441b9756e-Abstract-Conference.html)**

ICLR 2025 · Paper

ROUTE 研究如何让小型开源模型在生成 SQL 时减少选错表列和写错子句的情况。作者从问题与 SQL 配对中构建四类训练样本，让同一个模型学习表列匹配、查询生成、纠错与续写。推理时，模型合并直接选出的表列与初稿引用的表列，生成并检查查询，对涉及三张及以上表的查询再尝试截断续写。

[![ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL · 图 1](../assets/papers/P129_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/212b143b5a5d6b88feb0fb1441b9756e-Paper-Conference.pdf#page=3)

> **读图**　图 1　左侧将过滤和合成后的样例用于四项任务的联合微调。右侧展示从表列匹配到查询纠错的流程，涉及超过两张表的查询还进入续写分支。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/212b143b5a5d6b88feb0fb1441b9756e-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/D2I-ai/Route) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p13"></a>

**[Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html)**

ICLR 2025 · Paper

Spider 2.0 让模型在真实项目环境中完成企业数据库任务。模型需要查阅库表元数据、SQL 方言文档和项目代码，执行一条或多条查询，并根据运行结果修改代码。作者用 632 个任务评测了这一过程。

[![Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows · 图 1](../assets/papers/P13_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/46c10f6c8ea5aa6f267bcdabcb123f97-Paper-Conference.pdf#page=2)

> **读图**　图 1 把方言文档和项目代码放在查询环境里。模型可在执行过程中继续查阅这些材料，修正下一条语句。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

提出评测 [Spider 2.0](benchmarks.md#b06)

---

<a id="p25"></a>

**[Alpha-SQL: Zero-Shot Text-to-SQL using Monte Carlo Tree Search](https://proceedings.mlr.press/v267/li25dt.html)**

ICML 2025 · Paper

Alpha-SQL 用蒙特卡洛树搜索构造 SQL。语言模型在每个中间状态提出选表、定位字段值、生成或修订查询等动作，形成多条候选路径。系统比较候选 SQL 的执行结果，用结果一致性为搜索提供反馈，并从候选中选出最终查询。

[![Alpha-SQL: Zero-Shot Text-to-SQL using Monte Carlo Tree Search · 图 3](../assets/papers/P25_fig3.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/li25dt/li25dt.pdf#page=4)

> **读图**　图 3 左侧的模型提出下一步动作，中部搜索树扩展候选路径，右侧才根据执行结果的一致性选出查询。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/li25dt.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/Alpha-SQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p91"></a>

**[Are Large Language Models Ready for Multi-Turn Tabular Data Analysis?](https://proceedings.mlr.press/v267/li25aj.html)**

ICML 2025 · Paper

CoTA 用多智能体模拟业务人员和分析人员围绕表格展开的连续对话，再标注每轮应完成的操作与答案。评测区分常规分析、执行操作、使用私有库及两者结合的场景，分别检查代码题和选择题。作者比较了直接作答、调用工具和利用对话反思的分析方式，考察模型如何将先前信息用于后续问题。

[![Are Large Language Models Ready for Multi-Turn Tabular Data Analysis? · 图 2](../assets/papers/P91_fig2.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/li25aj/li25aj.pdf#page=4)

> **读图**　图 2　从表格资源出发，模拟环境为不同角色设置目标和场景，记录多轮交互，再从日志中整理出可评分的问题与答案。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/li25aj.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/tapilot-crossing/tapilot_code) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p102"></a>

**[AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML](https://proceedings.mlr.press/v267/trirat25a.html)**

ICML 2025 · Paper

AutoML-Agent 从自然语言需求中提取数据、任务和约束，检索外部资料并拟定多套方案。数据和模型智能体先模拟数据处理和模型选择，再由操作智能体生成、运行和调试代码。论文分别检验代码能否执行、模型表现如何，以及附加约束如何影响两者。

[![AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML · 图 2](../assets/papers/P102_fig2.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/trirat25a/trirat25a.pdf#page=4)

> **读图**　图 2　从需求校验、检索规划到数据处理和模型搜索，多个智能体分工形成实现方案。右侧的验证步骤会把不合要求的结果退回修订。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/trirat25a.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/deepauto-ai/automl-agent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p26"></a>

**[Structure-Guided Large Language Models for Text-to-SQL Generation](https://proceedings.mlr.press/v267/zhang25k.html)**

ICML 2025 · Paper

SGU-SQL 分别将用户问题的句法与语义依赖、数据库的表列关系表示为图，再对齐问题中的概念与库表。系统按 SQL 语法把复杂查询拆成子任务，将相关结构和子任务写入提示，指导语言模型生成完整查询。

[![Structure-Guided Large Language Models for Text-to-SQL Generation · 图 1](../assets/papers/P26_fig1.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/zhang25k/zhang25k.pdf#page=3)

> **读图**　图 1 左侧的两张图分别描述问题和库表。对齐后的节点关系进入右侧的子任务提示，用来确定每步涉及的字段。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/zhang25k.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p97"></a>

**[SQL-R1: Training Natural Language to SQL Reasoning Model By Reinforcement Learning](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf)**

NeurIPS 2025 · Paper

多表连接和嵌套查询往往有多种写法。SQL-R1 为同一问题采样多条推理路径，把输出格式、能否执行、结果是否正确和推理长度合成奖励，用组内相对得分更新模型。作者比较了冷启动和合成数据的影响，并在 Spider、BIRD 及改写问题上测试生成的 SQL。

[![SQL-R1: Training Natural Language to SQL Reasoning Model By Reinforcement Learning · 图 1](../assets/papers/P97_fig1.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf#page=2)

> **读图**　图 1　上方展示监督微调如何学习示例，另一条路径把候选查询送入数据库，执行反馈参与下一轮训练。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/IDEA-FinAI/SQL-R1) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p70"></a>

**[SQLens: An End-to-End Framework for Error Detection and Correction in Text-to-SQL](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html)**

NeurIPS 2025 · Paper

SQLens 用于排查能执行却答非所问的 SQL。它从查询计划、数据库元数据和模型对问题的理解中收集可疑子句，用弱监督汇总这些信号并估计查询是否正确。模型每轮优先修复一个关键问题，重新检测后再继续，最后比较原查询与修订版，选出更符合提问的版本。

[![SQLens: An End-to-End Framework for Error Detection and Correction in Text-to-SQL · 图 1](../assets/papers/P70_fig1.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/c57812dee8acade8c5e385260b2cde28-Paper-Conference.pdf#page=2)

> **读图**　图 1 中，修复器每次处理选择器指出的一项问题，再把新查询送回检测器。最后的审核器决定采用原稿还是修订稿。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p71"></a>

**[SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html)**

NeurIPS 2025 · Paper

用户报告 SQL 问题时，模型需要根据故障描述和原查询判断哪里出错，并保留用户原意。BIRD-CRITIC 在新数据库环境中重现真实问题，要求修订后的 SQL 通过该任务的全部测试。作者还构建 SIX-GYM，从正确查询反推故障，借助修复计划生成交互轨迹并微调出 BIRD-FIXER。

[![SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications · 图 2](../assets/papers/P71_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bfbf4ec87e1e331f0b1adc483b53b6b-Paper-Conference.pdf#page=3)

> **读图**　图 2 将用户报告里的故障移入新的数据库环境。问题、错误查询、参考修复和测试随环境一起重写，以便复现并验证同一类错误。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

提出评测 [BIRD-CRITIC](benchmarks.md#b22)

---

<a id="p105"></a>

**[Automatic Database Configuration Debugging using Retrieval-Augmented Language Models](https://doi.org/10.1145/3709663)**

SIGMOD 2025 · Paper

Andromeda 面向数据库配置故障诊断。系统离线索引历史问题和数据库手册，在线根据用户描述检索相关材料，结合目标数据库的异常运行指标，推断可能需要调整的参数及取值。作者分别考察推荐参数与参考答案的重合程度，以及应用配置后实际解决问题的比例。

[![Automatic Database Configuration Debugging using Retrieval-Augmented Language Models · 图 3](../assets/papers/P105_fig3.png)](https://arxiv.org/pdf/2412.07548#page=4)

> **读图**　图 3　下半部分将历史问答和手册编码入库。上半部分汇合文档检索和运行指标分析结果，由推理模块给出配置建议。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709663) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/Andromeda) · [数据管理](topics/management.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p36"></a>

**[Reliable Text-to-SQL with Adaptive Abstention](https://doi.org/10.1145/3709719)**

PACMMOD (SIGMOD) 2025 · Paper

当同一个词可能指向不同表或列时，RTS 在选择表和列的过程中识别容易出错的位置。它用共形预测校准语言模型各隐藏层的分类器，汇总预测后定位有疑问的表或列。系统可以暂停作答，也可以请用户确认候选项，再将选中的表和列交给 SQL 生成模型。

[![Reliable Text-to-SQL with Adaptive Abstention · 图 2](../assets/papers/P36_fig2.png)](https://arxiv.org/pdf/2501.10858#page=2)

> **读图**　图 2 中的 race 有多种解释。三个分支分别展示暂停作答、请用户核实表名，以及让用户从候选项中给出线索。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709719) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p44"></a>

**[AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf)**

PVLDB 2025 · Paper

用户问哪个国家二月获得的奖牌最多，表里却只在选手姓名旁标出国家代码，日期和奖牌数也可能格式不一。AutoPrep 先把问题写成类似 SQL 的分析草稿，逐个子句确定要派生、规范化或保留哪些列。不同智能体分工编写和执行 Python 代码，依据报错修正程序，再把处理后的表交给问答模型。

[![AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework · 图 4](../assets/papers/P44_fig4.png)](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf#page=6)

> **读图**　图 4 的奖牌统计需要按国家和月份分组。流程先从姓名旁提取国家代码，并统一日期和计数格式，再把表交给分析器。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/AutoPrep) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p43"></a>

**[DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing](https://doi.org/10.14778/3746405.3746426)**

PVLDB 2025 · Paper

从长合同中一次提取多类条款容易遗漏内容。DocETL 接收用户用 YAML 描述的处理流程，智能体可按条款类型拆分抽取任务，或将长文分块、补入邻近上下文再汇总。系统为任务生成检查标准，在样本文档上比较候选方案，选出用于处理整批文档的流程。

[![DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing · 图 1](../assets/papers/P43_fig1.png)](https://arxiv.org/pdf/2410.12189#page=2)

> **读图**　图 1 以按人汇总违规记录为例。优化器可以拆开抽取任务，也可以分块处理文档，随后继续评估新生成的操作。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3746405.3746426) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ucbepic/docetl) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

配套实现 [DocETL](projects.md#o13)

---

<a id="p38"></a>

**[OmniSQL: Synthesizing High-quality Text-to-SQL Data at Scale](https://doi.org/10.14778/3749646.3749723)**

PVLDB 2025 · Paper

为了让模型学会处理不同领域和难度的查询，作者从网页表格推演业务场景，构造带主外键的关系数据库，再按复杂度生成 SQL。系统为每条 SQL 生成不同风格的提问，筛选语义一致的表述，并按执行结果投票选出推理过程。作者将这些样本整理成 SynSQL-2.5M，并与 Spider 和 BIRD 样本一起微调出 OmniSQL 系列模型。

[![OmniSQL: Synthesizing High-quality Text-to-SQL Data at Scale · 图 1](../assets/papers/P38_fig1.png)](https://arxiv.org/pdf/2503.02240#page=4)

> **读图**　图 1 从数据表逐步构造 SQL、问题和推理说明。每一步各有筛选条件，前一步留下的样本决定下一步的输入。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3749646.3749723) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/OmniSQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p119"></a>

**[QUEST: Query Optimization in Unstructured Document Analysis](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf)**

PVLDB 2025 · Paper

在法律文书等文本上执行查询时，同一属性在不同文档中的抽取成本可能差异很大。QUEST 先用文档摘要筛选来源，再从样本文档中找到包含目标属性的片段，用这些示例检索其他文档中的证据。执行时，系统逐篇估计抽取成本，结合条件通过率安排过滤顺序，并把连接条件转为可提前执行的过滤操作，减少无效抽取。

[![QUEST: Query Optimization in Unstructured Document Analysis · 图 1](../assets/papers/P119_fig1.png)](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf#page=4)

> **读图**　图 1　上层展示文档与片段两级索引，中层从样本文档提取属性证据以检索相关片段。下层展示如何逐篇调整过滤顺序，以及将连接转化为过滤的过程。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/qiyandeng/QUEST) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p45"></a>

**[Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf)**

PVLDB 2025 · Paper

LOTUS 将筛选、连接、排序和聚合等数据库操作扩展为可接受自然语言条件的语义算子。每个算子以高质量参考算法定义预期行为，优化器在满足统计准确性要求的前提下选择成本更低的实现。作者展示了多种算子的加速方法；其准确性保证针对单个算子与参考算法的一致程度，而非整条查询的最终正确性。

[![Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS · 图 1](../assets/papers/P45_fig1.png)](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf#page=2)

> **读图**　图 1 先检索相关论文，再按摘要中的基线比较筛选，最后汇总入选摘要。筛选条件决定哪些论文会进入最终综述。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/lotus-data/lotus) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p107"></a>

**[SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf)**

PVLDB 2025 · Paper

用户连续问数时，常省略上一轮的筛选条件或使用含义不明确的业务术语。SiriusBI 从对话中补齐条件，检索业务知识并按需追问，再根据领域和标注数据选择直接生成 SQL 或先构造语义表示。分析模块根据查询结果拆分任务，调用统计和预测工具生成报告。

[![SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence · 图 2](../assets/papers/P107_fig2.png)](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf#page=3)

> **读图**　图 2　上方从对话补全走向意图澄清，中间的知识库为选表和查询提供业务定义。下方将 SQL 结果交给数据准备与分析工具。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TencentBigData-SiriusAI/SiriusBI) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p108"></a>

**[Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf)**

PVLDB 2025 · Paper

面对陌生数据库，TiInsight 先从列到表再到整个库逐层归纳数据含义。系统用这些摘要识别歧义并拆解问题，筛出相关表列后生成 SQL，再根据执行计划与运行反馈修正查询。TiChart 根据结果列的类型和绘图规则选择图表。

[![Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models · 图 1](../assets/papers/P108_fig1.png)](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf#page=3)

> **读图**　图 1　左侧按列、表、库汇总数据上下文。右侧自下而上展示问题拆解、TiSQL 查询与 TiChart 可视化。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p104"></a>

**[Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation](https://doi.org/10.14778/3742728.3742734)**

PVLDB 2025 · Paper

MegaTran 处理用户只给出少量输入输出示例、转换规则不完整的场景。轻量模型先识别转换类型，补充任务说明，再由更大的模型生成代码。执行器用示例检查代码，出错时反馈修复建议，必要时检索相关库的文档。论文比较了不同数据转换任务的正确率和模型调用成本。

[![Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation · 图 4](../assets/papers/P104_fig4.png)](https://www.vldb.org/pvldb/vol18/p2371-tang.pdf#page=5)

> **读图**　图 4　图中展开了代码生成阶段。生成的程序先接受测试，未通过时可根据错误反馈修改代码，或把相关文档补入提示后重试。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3742728.3742734) · [![](../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/megatran) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回年份导航](#top)

<a id="year-2024"></a>

## 2024

<a id="p98"></a>

**[Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f53fd88a4340063ecd258c0ae9948b40-Abstract-Conference.html)**

ICLR 2024 · Paper

Chain-of-Table 用一张随推理过程变化的表来保存中间结果。模型先根据问题、当前表格和操作历史选择函数，再生成参数并执行筛选、分组或排序。下一轮直接读取处理后的表，直到能回答问题或核实陈述。论文在 WikiTQ 和 TabFact 上分别评测这两项能力。

[![Chain-of-Table: Evolving Tables in the Reasoning Chain for Table Understanding · 图 2](../assets/papers/P98_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2024/file/f53fd88a4340063ecd258c0ae9948b40-Paper-Conference.pdf#page=5)

> **读图**　图 2　左侧根据表格和操作历史选择下一步函数，右侧为选定的函数填入参数。执行结果成为下一轮的输入。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f53fd88a4340063ecd258c0ae9948b40-Abstract-Conference.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p113"></a>

**[OpenTab: Advancing Large Language Models as Open-domain Table Reasoners](https://proceedings.iclr.cc/paper_files/paper/2024/hash/055ff1d86ca33e84c744cf8cca65ec8f-Abstract-Conference.html)**

ICLR 2024 · Paper

OpenTab 处理没有指定证据表的问答与事实核验。系统检索候选表和样本行，逐表生成从选列到聚合的多级 SQL，并按问题与 SQL 的相似度重排表。复杂查询失败或返回空结果时，系统回退到较简单的查询，再结合执行结果、表结构与样本行作答。

[![OpenTab: Advancing Large Language Models as Open-domain Table Reasoners · 图 1](../assets/papers/P113_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2024/file/055ff1d86ca33e84c744cf8cca65ec8f-Paper-Conference.pdf#page=2)

> **读图**　图 1　检索器找到相关表，行筛选器挑选样本，生成器编写 SQL。阅读模块用查询结果比较球员在两项赛事中的胜场。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2024/hash/055ff1d86ca33e84c744cf8cca65ec8f-Abstract-Conference.html) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p101"></a>

**[DS-Agent: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning](https://proceedings.mlr.press/v235/guo24b.html)**

ICML 2024 · Paper

面对一个新的建模任务，DS-Agent 在开发阶段从 Kaggle 经验中检索相近案例，制定实验计划、运行代码并根据验证结果修改方案。部署时，它检索开发阶段积累的成功解法，按新任务改写代码。作者分别评估反复试验后的模型表现和一次生成就能完成任务的比例。

[![DS-Agent: Automated Data Science by Empowering Large Language Models with Case-Based Reasoning · 图 3](../assets/papers/P101_fig3.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/guo24b/guo24b.pdf#page=4)

> **读图**　图 3　开发阶段围绕案例检索、代码执行和反馈修订展开。部署阶段从已经完成的实验中选择相似解法，直接改写为新任务的代码。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v235/guo24b.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/guosyjlu/DS-Agent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p11"></a>

**[InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks](https://proceedings.mlr.press/v235/hu24s.html)**

ICML 2024 · Paper

InfiAgent-DABench 评测智能体能否根据用户问题分析 CSV 文件并给出正确结果。作者构建了带参考答案和输出格式要求的分析题，让智能体规划步骤、编写并执行 Python，再核对最终答案。论文还比较了不同模型，并用同一框架评测专门训练的数据分析智能体。

[![InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks · 图 1](../assets/papers/P11_fig1.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hu24s/hu24s.pdf#page=2)

> **读图**　图 1 的沙箱执行代码并把输出交还智能体。评分环节检查智能体据此提交的答案，代码成功运行只完成了中间一步。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v235/hu24s.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/InfiAgent/InfiAgent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [InfiAgent-DABench](benchmarks.md#b05)

---

<a id="p99"></a>

**[SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ac840df270ac537dd74530a15c332684-Abstract-Datasets_and_Benchmarks_Track.html)**

NeurIPS Datasets and Benchmarks 2024 · Paper

SpreadsheetBench 从 Excel 论坛整理了 912 条操作指令，保留多表布局、格式等实际文件特征。作者为适合变换数据的题目构造多份测试文件，执行同一段代码并核对指定区域。评测既记录通过部分用例的得分，也统计所有用例都通过的指令比例。

[![SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation · 图 2](../assets/papers/P99_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2024/file/ac840df270ac537dd74530a15c332684-Paper-Datasets_and_Benchmarks_Track.pdf#page=4)

> **读图**　图 2　从论坛问题和原始附件出发，标注者整理输入、目标区域和参考答案，再改变数据，逐份执行并核对同一个解法。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ac840df270ac537dd74530a15c332684-Abstract-Datasets_and_Benchmarks_Track.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/SpreadsheetBench) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="p96"></a>

**[CodeS: Towards Building Open-source Language Models for Text-to-SQL](https://doi.org/10.1145/3654930)**

SIGMOD 2024 · Paper

CodeS 在代码模型上继续训练 SQL、自然语言和代码语料，再把与问题相关的表、字段和数据库取值组织成提示。进入新领域时，既可以从业务问题生成 SQL，也可以用查询模板反推问题。论文分别评估监督微调和少样本提示两种用法，并测试模型对数据库结构与问法变化的适应性。

[![CodeS: Towards Building Open-source Language Models for Text-to-SQL · 图 3](../assets/papers/P96_fig3.png)](https://arxiv.org/pdf/2402.16347#page=5)

> **读图**　图 3　预训练与数据库提示共同服务于微调和少样本推理。右上角展示了如何从自然语言问题或 SQL 模板扩充新领域样本。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3654930) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/codes) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p117"></a>

**[Agent-OM: Leveraging LLM Agents for Ontology Matching](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf)**

PVLDB 2024 · Paper

两套本体可能用不同名称或编码表达同一概念。Agent-OM 的检索智能体提取实体名称、词义、关系和元数据，写入关系库与向量库。匹配智能体融合多路检索排名、核验候选，再交换两套本体的角色，保留双向一致的映射。

[![Agent-OM: Leveraging LLM Agents for Ontology Matching · 图 1](../assets/papers/P117_fig1.png)](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf#page=3)

> **读图**　图 1　上下两个智能体共享关系库与向量库。分别以每套本体为起点执行后，合并工具取两次映射的交集。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/qzc438/ontology-llm) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p112"></a>

**[Chorus: Foundation Models for Unified Data Discovery and Exploration](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf)**

PVLDB 2024 · Paper

Chorus 把表格样本、元数据和任务示例交给同一模型，判断表的类别、标注列的语义类型或预测两张表可在哪些列上连接。系统核对输出是否符合本体或真实列名，发现虚构标签时用合法候选改写对话历史，再继续处理后续任务。

[![Chorus: Foundation Models for Unified Data Discovery and Exploration · 图 2](../assets/papers/P112_fig2.png)](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf#page=3)

> **读图**　图 2　表格样本和任务说明共同进入模型。检查器判断输出是否合法，发现无效标签时先修正上下文，减少错误向下一项任务传播。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/mkyl/CHORUS) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p57"></a>

**[D-Bot: Database Diagnosis System using Large Language Models](https://doi.org/10.14778/3675034.3675043)**

PVLDB 2024 · Paper

D-Bot 接收数据库告警，结合异常时段的运行指标和查询日志查找根因。系统先从诊断文档整理知识并登记工具，再按告警为不同领域的智能体检索相关知识与工具。各智能体用树搜索比较诊断路径，遇到多重原因时交叉复核，汇总证据、根因和处理建议形成报告。

[![D-Bot: Database Diagnosis System using Large Language Models · 图 3](../assets/papers/P57_fig3.png)](https://arxiv.org/pdf/2312.01454#page=4)

> **读图**　图 3 左侧准备文档和工具，中间按告警选择诊断路径。右侧的多位专家在汇总报告前交叉核对各自找到的原因。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3675034.3675043) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/DB-GPT) · [数据管理](topics/management.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p126"></a>

**[GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf)**

PVLDB 2024 · Paper

数据库有数百个配置参数，逐次运行工作负载寻找合适的取值组合代价高。GPTuner 用语言模型从手册和网页提取推荐值、上下界与特殊取值，再按目标负载筛选参数。优化器先在少量候选值上试运行，再沿用已经学到的性能模型，在更细的范围内搜索，以实际吞吐量或延迟选择配置。

[![GPTuner: A Manual-Reading Database Tuning System via GPT-Guided Bayesian Optimization · 图 3](../assets/papers/P126_fig3.png)](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf#page=5)

> **读图**　图 3　上方将手册和网页中的参数建议整理为结构化记录，右侧按负载筛选参数并限定取值范围。左下方的优化器先粗搜再细搜，把实测表现最好的参数组合返回给用户。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/SolidLao/GPTuner) · [数据管理](topics/management.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p46"></a>

**[ReAcTable: Enhancing ReAct for Table Question Answering](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf)**

PVLDB 2024 · Paper

表格中的一列可能同时包含姓名和国家缩写，回答按国家统计的问题需要先拆出信息。ReAcTable 让模型每轮选择执行 SQL、运行 Python 或直接回答。执行器把变换后的中间表交回模型，供下一轮继续筛选和聚合，系统还可对多次尝试的答案进行投票。

[![ReAcTable: Enhancing ReAct for Table Question Answering · 图 1](../assets/papers/P46_fig1.png)](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf#page=2)

> **读图**　图 1 先用 SQL 选出前十名车手，接着用 Python 拆出国家缩写，最后交回 SQL 按国家计数。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/yunjiazhang/ReAcTable) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="p10"></a>

**[Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation](https://doi.org/10.14778/3641204.3641221)**

PVLDB 2024 · Paper

作者在相同数据集上比较了表结构怎样写进提示、怎样挑选示例，以及示例长度与执行准确率的关系。基于这些实验，DAIL-SQL 用建表语句描述目标数据库，结合问题相似度和预测 SQL 的结构挑选示例。示例只保留问题和 SQL，以减少提示长度。

[![Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation · 图 7](../assets/papers/P10_fig7.png)](https://arxiv.org/pdf/2308.15363#page=12)

> **读图**　图 7 的横轴是平均提示长度，纵轴是执行准确率。同一面板内，越靠左上方的配置用越短的提示取得越高的准确率。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3641204.3641221) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回年份导航](#top)

<a id="year-2023"></a>

## 2023

<a id="p07"></a>

**[RESDSQL: Decoupling Schema Linking and Skeleton Parsing for Text-to-SQL](https://arxiv.org/abs/2302.05965)**

AAAI 2023 · Paper

多表查询需要同时选对表和字段，还要确定如何组合 SQL 操作。RESDSQL 先根据问题给表和字段打分，筛选并排序后交给 T5。解码器先生成含关键字和占位符的查询骨架，再据此生成完整 SQL，最后从候选中选出第一条可执行的查询。

[![RESDSQL: Decoupling Schema Linking and Skeleton Parsing for Text-to-SQL · 图 2](../assets/papers/P07_fig2.png)](https://arxiv.org/pdf/2302.05965#page=3)

> **读图**　图 2 从下往上读。底部对表列排序，顶部先生成红色的 SQL 骨架，再补齐蓝色的查询细节。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2302.05965) · [![](../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/RESDSQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="p128"></a>

**[Dr.Spider: A Diagnostic Evaluation Benchmark towards Text-to-SQL Robustness](https://openreview.net/forum?id=Wc5bmZZU9cy)**

ICLR 2023 · Paper

Dr.Spider 从 Spider 开发集构造约 1.5 万对样例，覆盖数据库、自然语言问题和 SQL 三类变化。改列名或换种问法时，模型需要保持原有查询含义，而改变排序方向或返回数量时，问题和参考 SQL 同步修改，模型也应相应调整查询。研究者逐类比较改动前后的执行准确率，并统计原本答对的样例中还有多少能继续答对。

[![Dr.Spider: A Diagnostic Evaluation Benchmark towards Text-to-SQL Robustness · 图 1](../assets/papers/P128_fig1.png)](https://arxiv.org/pdf/2301.08881#page=2)

> **读图**　图 1　PICARD 原先能查出最年轻的三名获胜者及排名。改列名后模型遗漏限制，改问法后选错字段，要求返回八人时则把人数误解为年龄。

[![](../assets/icons/file.svg) 论文原文](https://openreview.net/forum?id=Wc5bmZZU9cy) · [![](../assets/icons/github.svg) 官方代码](https://github.com/awslabs/diagnostic-robustness-text-to-sql) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="p08"></a>

**[Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html)**

NeurIPS 2023 · Paper

BIRD 用真实数据库中的问题检验模型能否生成结果正确、执行高效的 SQL。题目要求模型处理带单位或格式不一致的字段值，并利用随题提供的领域知识。作者分别比较查询结果和执行耗时，用两项指标衡量模型在大型数据库上的表现。

[![Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs · 图 2](../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

> **读图**　图 2 将提问与编写 SQL 分给不同的标注者。两组人都要先通过各自的培训考核，才进入正式标注。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/AlibabaResearch/DAMO-ConvAI/tree/main/bird) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

提出评测 [BIRD](benchmarks.md#b04)

---

<a id="p93"></a>

**[DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction](https://papers.neurips.cc/paper_files/paper/2023/hash/72223cc66f63ca1aa59edaec1b3670e6-Abstract-Conference.html)**

NeurIPS 2023 · Paper

DIN-SQL 先识别问题涉及的表、字段和取值，再将查询分为简单、复杂但不嵌套、复杂且嵌套三类。不同类别使用不同示例和生成步骤，嵌套问题先求解子问题，最后由模型检查并修正 SQL。作者在 Spider 和 BIRD 上评测执行结果，并逐一移除模块考察各步骤的影响。

[![DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction · 图 2](../assets/papers/P93_fig2.png)](https://papers.neurips.cc/paper_files/paper/2023/file/72223cc66f63ca1aa59edaec1b3670e6-Paper-Conference.pdf#page=4)

> **读图**　图 2　字段匹配的结果进入分类与分解模块。三条生成路径对应三类查询，最后汇合到同一个纠错步骤。

[![](../assets/icons/file.svg) 论文原文](https://papers.neurips.cc/paper_files/paper/2023/hash/72223cc66f63ca1aa59edaec1b3670e6-Abstract-Conference.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/MohammadrezaPourreza/Few-shot-NL2SQL-with-prompting) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回年份导航](#top)

<a id="year-2022"></a>

## 2022

<a id="p118"></a>

**[MultiHiertt: Numerical Reasoning over Multi Hierarchical Tabular and Textual Data](https://aclanthology.org/2022.acl-long.454/)**

ACL 2022 · Paper

MultiHiertt 从企业年报构建问答样本，为每道题标注支撑证据与推理步骤。例如，要计算上一年获得资金最多的部门销售额增加了多少，模型须先在资金表中确定部门，再到销售表中找到两年的对应数据。基线 MT2Net 将单元格与各级行列表头写成句子，连同正文检索证据，再选择抽取原文片段或生成并执行算术程序。

[![MultiHiertt: Numerical Reasoning over Multi Hierarchical Tabular and Textual Data · 图 3](../assets/papers/P118_fig3.png)](https://aclanthology.org/2022.acl-long.454.pdf#page=6)

> **读图**　图 3　左侧问题要求先按资金额确定部门，再计算销售额增量。检索模块从表格和正文筛选证据，右侧推理模块按答案类型选择片段抽取或程序计算。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2022.acl-long.454/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/psunlpgroup/MultiHiertt) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

[↑ 返回年份导航](#top)

<a id="year-2021"></a>

## 2021

<a id="p127"></a>

**[KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers](https://aclanthology.org/2021.acl-long.176/)**

ACL 2021 · Paper

KaggleDBQA 从八个真实数据库收集问题，保留缩写列名和领域编码，让提问者看列说明和样本行，避免直接照抄原列名。研究者将列说明拼到列名后，重新计算问题与列的匹配关系，再用其他数据库做领域适配，用少量目标库样例微调。实验在同一测试集上分别比较这些步骤，检查模型能否选对字段并补齐隐含条件。

[![KaggleDBQA: Realistic Evaluation of Text-to-SQL Parsers · 图 1](../assets/papers/P127_fig1.png)](https://aclanthology.org/2021.acl-long.176.pdf#page=2)

> **读图**　图 1　要找出威斯康星州获得联邦拨款最多的学区，先按州代码连接两张表，再用列说明将拨款总额对应到 t_fed_rev，降序排列并取第一行。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2021.acl-long.176/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

[↑ 返回年份导航](#top)

<a id="year-2020"></a>

## 2020

<a id="p05"></a>

**[RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers](https://aclanthology.org/2020.acl-main.677/)**

ACL 2020 · Paper

RAT-SQL 将自然语言问题转换为 SQL，重点解决模型面对未见过的数据库时如何选对表和字段。它把问题中的词与表名、字段名及字段取值相匹配，再通过关系感知自注意力将这些线索与表的主外键关系共同编码。树形解码器利用编码结果选择表和字段，按 SQL 语法生成查询。

[![RAT-SQL: Relation-Aware Schema Encoding and Linking for Text-to-SQL Parsers · 图 4](../assets/papers/P05_fig4.png)](https://aclanthology.org/2020.acl-main.677.pdf#page=6)

> **读图**　图 4 的树展开到 WHERE 时，解码器用下方的问题与字段表示给各列打分，决定条件落在哪一列。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2020.acl-main.677/) · [![](../assets/icons/github.svg) 官方代码](https://github.com/Microsoft/rat-sql) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

[↑ 返回年份导航](#top)
