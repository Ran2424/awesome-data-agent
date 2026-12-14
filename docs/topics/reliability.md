<a id="top"></a>

# <img src="../../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信性、安全性与评测 · Trustworthiness, Security & Evaluation

[返回目录](../../README.md) · 共 112 条 · 主主题 34 条 · 关联 78 条

> **如何核验查询与分析结果，保障数据访问和操作安全，并评测智能体的表现？**
>
> 安全与治理贯穿检索、生成和执行。验证检查单次结果，诊断定位并修复错误，系统评测与可观测性关注成组测试和运行表现。

[查询与结果验证 (31)](#verification) · [置信度估计与不确定性处理 (9)](#uncertainty) · [错误诊断与修复 (28)](#debugging) · [安全、隐私与数据治理 (16)](#governance) · [成本与执行效率 (19)](#efficiency) · [系统评测与可观测性 (57)](#evaluation)

<a id="verification"></a>

## 查询与结果验证 · Query & Result Verification

如何判断一条查询及其结果是否满足用户要求，并有数据支持？

<a id="item-p34"></a>

**[PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents](../papers.md#p34)**

**Findings of ACL 2026** · Paper

PV-SQL 处理两类常见错误，一类是误解数据库中的取值，另一类是生成 SQL 时遗漏问题中的要求。智能体先试查少量记录，确认名称缩写、字段含义等信息，再结合规则提取的约束生成 SQL。验证器检查语法、执行结果和对应的 SQL 结构，把报错或遗漏的约束交给模型逐轮修订。

[![PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents · 图 2](../../assets/papers/P34_fig2.png)](https://aclanthology.org/2026.findings-acl.1286.pdf#page=5)

> **读图**　图 2 的试查已确认加州缩写和延迟发货的定义，验证器仍发现年份条件缺失。查准字段值与覆盖全部要求是两项独立检查。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-acl.1286/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/magic-YuanTian/PV-SQL) · 主主题 · [查询与结果验证](#verification) · [错误诊断与修复](#debugging)

---

<a id="item-p35"></a>

**[GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL](../papers.md#p35)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p35) · Paper

一条能运行的 SQL 也可能把筛选已有平均分误写成重新计算平均分。GBV-SQL 将问题拆解后生成查询，再把 SQL 反译成自然语言，逐项对照用户原意。验证器结合执行结果在初稿和修订稿中择一，检查器再修复格式与执行错误。作者还审查了 Spider 和 BIRD 中的问题、标准 SQL 和数据库错误对评分的影响。

[![GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL · 图 2](../../assets/papers/P35_fig2.png)](https://aclanthology.org/2026.acl-long.837.pdf#page=2)

> **读图**　图 2 把反译后的语义比较放在执行检查之前。前一步决定保留哪份草稿，后一步处理格式或执行问题。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.837/) · 主主题 · [查询与结果验证](#verification) · [错误诊断与修复](#debugging) · [系统评测与可观测性](#evaluation)

---

<a id="item-p59"></a>

**[Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](../papers.md#p59)**

**arXiv 2026** · Paper

字节跳动以版本化领域知识定义证据、计划和结果三类契约，分别检查诊断依据是否充分、分析计划是否合法以及任务是否真正完成。系统按检查结果补取证据或修订计划，必要时由人授权操作；分析任务中，模型使用 Pacta 领域语言表达计划，编译器依据受信任的指标、维度和统计粒度定义确定性生成 SQL，最终以结果条件判断任务是否完成。

[![Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes · 图 1](../../assets/papers/P59_fig1.png)](https://arxiv.org/pdf/2612.10222#page=5)

> **读图**　图 1 中的检查状态决定下一步是补充证据、修改计划还是结束。虚线回路标出了允许重试的位置。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.10222) · 主主题 · [查询与结果验证](#verification) · [安全、隐私与数据治理](#governance)

---

<a id="item-p94"></a>

**[DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework](../papers.md#p94)**

**SIGMOD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p94) · Paper

DeepEye-SQL 先根据问题筛选表、连接路径和取值，再用不同策略生成多条 SQL。系统逐项检查语法、逻辑和结果质量，将错误反馈给生成器修订。最后按执行结果分组，低置信度时再比较候选之间的分歧。作者在 BIRD 和 Spider 上分析了各模块的作用及仍未解决的错误。

[![DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework · 图 3](../../assets/papers/P94_fig3.png)](https://arxiv.org/pdf/2510.17586#page=5)

> **读图**　图 3　四个区域依次展示语义匹配、多路生成、工具检查和选择。检查失败的查询进入修订循环，执行结果的分组影响最终裁决。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3802035) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DeepEye-SQL) · 主主题 · [查询与结果验证](#verification) · [错误诊断与修复](#debugging) · [置信度估计与不确定性处理](#uncertainty)

---

<a id="item-p111"></a>

**[SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification](../papers.md#p111)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p111) · Paper

两条 SQL 在同一份数据上返回相同结果，换一份数据就可能出现差异。SpotIt 逐步扩大数据库规模上限，用约束求解寻找使两条查询产生不同结果的实例，再实际运行查询排除虚假反例。若未找到反例，验证结论只适用于给定边界和支持的 SQL 语义。

[![SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification · 图 3](../../assets/papers/P111_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/70e692da44c19710386648694e2b899b-Paper-Conference.pdf#page=6)

> **读图**　图 3　预测查询与参考查询进入有界验证器。找到候选反例后重新执行两条查询，只有结果确实不同才判为有效反例。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/70e692da44c19710386648694e2b899b-Abstract-Conference.html) · 主主题 · [查询与结果验证](#verification) · [系统评测与可观测性](#evaluation)

---

<a id="item-p115"></a>

**[Grounding Natural Language to SQL Translation with Data-Based Self-Explanations](../papers.md#p115)**

**ICDE 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p115) · Paper

一条 SQL 即使能运行，也可能答非所问。CycleSQL 依次执行候选查询，追溯产生结果的原始记录，把筛选、连接和聚合条件补入自然语言解释。推断模型据此核对原问题，选择首个通过验证的候选，若均未通过则回退至原首选。

[![Grounding Natural Language to SQL Translation with Data-Based Self-Explanations · 图 3](../../assets/papers/P115_fig3.png)](https://arxiv.org/pdf/2411.02948#page=3)

> **读图**　图 3　数据追踪器为结果找到来源，语义增强器补充查询操作。验证器根据解释决定接受当前 SQL 或继续检验下一条。

[![](../../assets/icons/file.svg) 论文原文](https://ieeexplore.ieee.org/document/11113103) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Kaimary/CycleSQL) · 主主题 · [查询与结果验证](#verification)

---

<a id="item-p131"></a>

**[Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning](../papers.md#p131)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p131) · Paper

表格问答中，选错一行就可能让后续计算出错。Table-Critic 先由判断智能体逐步检查推理过程，批评智能体按错误类型检索模板并定位首个错误。修订智能体从该步重新推导答案，检查通过后，整理智能体从修改记录中提炼模板供后续问题使用。

[![Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning · 图 1](../../assets/papers/P131_fig1.png)](https://aclanthology.org/2025.acl-long.853.pdf#page=2)

> **读图**　图 1　示例中，模型起初选错了球员所在的行。检查和批评智能体定位选行错误，修订智能体重新选择第 2 行并更新答案，下方展示模板树如何增添模板和分支。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.853/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Peiying-Yu/Table-Critic) · 主主题 · [查询与结果验证](#verification) · [错误诊断与修复](#debugging)

---

<a id="item-p30"></a>

**[MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training](../papers.md#p30)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p30) · Paper

多轮查询中，一条能执行的 SQL 也可能漏掉用户在前几轮指定的条件。MTSQL-R1 先用模型自己生成并答对的轨迹做监督微调，再用过程和结果奖励训练模型。模型执行候选查询，检查返回结果，再对照历史实体与条件核验，发现冲突就修改并重新执行，最后提交本轮 SQL。

[![MTSQL-R1: Towards Long-Horizon Multi-Turn Text-to-SQL via Agentic Training · 图 2](../../assets/papers/P30_fig2.png)](https://aclanthology.org/2026.acl-long.1563.pdf#page=3)

> **读图**　图 2 中间的对话展示了两种反馈。数据库报错帮助纠正字段名，对话记忆则用于检查修改后是否仍满足前文要求。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1563/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/taichengguo/MTSQL-R1) · 关联 · [查询与结果验证](#verification)

---

<a id="item-p49"></a>

**[Holmes-SQL: Benchmarking LLM Agents on Evidence-Aware Investigative Reasoning over Structured Databases](../papers.md#p49)**

**EMNLP 2026** · Paper

Holmes-SQL 用虚构案件测试智能体能否根据已有线索决定下一步查什么，并权衡不同记录的证明力。智能体只拿到案情片段和表结构，需要多轮执行 SQL，还原现场、确认受害者和嫌疑人，最后提交作案者编号。评测分别记录查询错误、证据召回、案件解答和误指无辜者的情况。

[![Holmes-SQL: Benchmarking LLM Agents on Evidence-Aware Investigative Reasoning over Structured Databases · 图 2](../../assets/papers/P49_fig2.png)](https://aclanthology.org/2026.emnlp-main.1267.pdf#page=5)

> **读图**　图 2 从案件脚本同时生成数据库记录和评分依据。证据清单可用来检查调查过程，即使最终答案错误，也能看出遗漏了哪些线索。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1267/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/anpc849/Holmes-SQL) · 关联 · [查询与结果验证](#verification) · [系统评测与可观测性](#evaluation)

---

<a id="item-p50"></a>

**[JudgeSQL: Reasoning over SQL Candidates with Weighted Consensus Tournament](../papers.md#p50)**

**EMNLP 2026** · Paper

同一问题生成多条 SQL 后，出现次数最多的结果也可能答错。JudgeSQL 按执行结果分组，每组抽一条代表查询，由经过推理蒸馏和强化学习的评判模型结合问题、模式和返回结果进行双向两两比较。系统将各组胜场数乘以组内候选数，返回得分最高组的代表 SQL。

[![JudgeSQL: Reasoning over SQL Candidates with Weighted Consensus Tournament · 图 2](../../assets/papers/P50_fig2.png)](https://aclanthology.org/2026.emnlp-main.1880.pdf#page=4)

> **读图**　图 2 先把同一结果的候选合并，每组只派一条查询参与比较。组内候选数在最后计算加权胜场时才起作用。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.1880/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Jiayuan-Bai/JudgeSQL) · 关联 · [查询与结果验证](#verification)

---

<a id="item-p55"></a>

**[CHESS: Contextual Harnessing for Efficient SQL Synthesis](../papers.md#p55)**

**arXiv 2024** · Paper

CHESS 从问题中提取关键词，在数据库中查找对应取值，并从目录中检索字段解释。面对大型数据库，它先筛列、选表，再确定生成 SQL 所需的字段。候选查询若报错或返回空集，模型会依据执行反馈修订。在算力充足的配置中，模型还会针对候选间的语义差异编写自然语言测试，选出通过测试最多的查询。

[![CHESS: Contextual Harnessing for Efficient SQL Synthesis · 图 2](../../assets/papers/P55_fig2.png)](https://arxiv.org/pdf/2405.16755#page=5)

> **读图**　图 2 围绕最快圈速查询展开。前段用取值和字段说明缩小范围，后段用自然语言测试比较不同候选的含义。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2405.16755) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ShayanTalaei/CHESS) · 关联 · [查询与结果验证](#verification)

---

<a id="item-p72"></a>

**[PARROT: A Benchmark for Evaluating LLMs in Cross-System SQL Translation](../papers.md#p72)**

**arXiv 2025** · Paper

PARROT 评测模型将已有 SQL 迁移到另一数据库方言后，查询能否执行并保持结果一致。作者从公开基准和企业迁移任务中筛选查询，结合规则工具、模型和人工修订生成参考译文，再用方言解析器与测试数据核对。基准分别报告目标系统可执行率和结果一致率。

[![PARROT: A Benchmark for Evaluating LLMs in Cross-System SQL Translation · 图 2](../../assets/papers/P72_fig2.png)](https://arxiv.org/pdf/2509.23338#page=4)

> **读图**　图 2 从公开查询和企业任务出发，经脱敏和标注得到方言对。语法核查与结果核查分别处理能否运行和含义是否一致。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2509.23338) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/OpenDataBox/PARROT) · 关联 · [查询与结果验证](#verification) · [系统评测与可观测性](#evaluation)

---

<a id="item-p76"></a>

**[APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL](../papers.md#p76)**

**KDD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p76) · Paper

表名和字段说明难以确定实际存储格式时，APEX-SQL 先把问题写成逻辑计划，筛出候选字段并并行试查，核实列的作用和跨表连接关系。生成查询时，系统按计划涉及的操作检索检查事项，例如排序前检查空值。智能体根据试查结果调整计划、生成候选并确认 SQL。

[![APEX-SQL: Talking to the Data via Agentic Exploration for Text-to-SQL · 图 2](../../assets/papers/P76_fig2.png)](https://arxiv.org/pdf/2602.16720#page=4)

> **读图**　图 2 上半部用逻辑计划指导表列探查，下半部根据具体操作检索编写提示，再用试查证据核对最终 SQL。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818075) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Tencent/APEX-SQL-Project) · 关联 · [查询与结果验证](#verification)

---

<a id="item-p77"></a>

**[PExA: Parallel Exploration Agent for Complex Text-to-SQL](../papers.md#p77)**

**ACL 2026** · Paper

为减少复杂查询逐步探查数据库的等待时间，PExA 把用户问题拆成可独立验证的测试项，并行生成和执行短 SQL。规划器根据返回内容决定是否还需补测，生成器再依据已验证的测试结果合成完整查询。系统执行最终 SQL，并将其反译成自然语言核对原问题。

[![PExA: Parallel Exploration Agent for Complex Text-to-SQL · 图 1](../../assets/papers/P77_fig1.png)](https://aclanthology.org/2026.acl-short.48.pdf#page=3)

> **读图**　图 1 中，短查询的结果先回到规划器，由它决定是否补测。完整 SQL 还需经过执行和语义核对。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-short.48/) · 关联 · [查询与结果验证](#verification) · [成本与执行效率](#efficiency)

---

<a id="item-p89"></a>

**[DPC: Training-Free Text-to-SQL Candidate Selection via Dual-Paradigm Consistency](../papers.md#p89)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p89) · Paper

DPC 先在原库执行候选 SQL，按结果分组，从主要分歧中选出一对候选。智能体裁剪表结构并生成能暴露两条查询逻辑差异的测试数据，再独立编写 Python 代码解题。系统在同一小库上比较 SQL 和 Python 的输出，据此选择候选。作者在 BIRD 和 Spider 上比较了它与投票等选择方法。

[![DPC: Training-Free Text-to-SQL Candidate Selection via Dual-Paradigm Consistency · 图 2](../../assets/papers/P89_fig2.png)](https://aclanthology.org/2026.acl-long.313.pdf#page=4)

> **读图**　图 2　先从执行结果不同的候选组中选出代表，再构造区分两者的小库。SQL 与 Python 分别运行，输出经归一化和匹配后用于评分。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.313/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DPC) · 关联 · [查询与结果验证](#verification)

---

<a id="item-p92"></a>

**[ST-Raptor: LLM-Powered Semi-Structured Table Question Answering](../papers.md#p92)**

**SIGMOD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p92) · Paper

面对多层表头或跨行跨列的表格，直接转成关系表可能丢失单元格的上下文。ST-Raptor 把表头与数据之间的层级关系编码成树，将问题拆成可执行的树操作，再从相关单元格生成答案。验证器检查执行过程，并尝试从答案反向重建问题，判断结果是否可靠。

[![ST-Raptor: LLM-Powered Semi-Structured Table Question Answering · 图 3](../../assets/papers/P92_fig3.png)](https://dbgroup.cs.tsinghua.edu.cn/ligl/papers/SIGMOD26-TQA.pdf#page=9)

> **读图**　图 3　上半部分将表格布局转成树。下半部分把子问题转成操作序列，检索子表并汇总答案，右侧验证器再检查操作和结果。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3769829) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/weAIDB/ST-Raptor) · 关联 · [查询与结果验证](#verification)

---

<a id="item-p102"></a>

**[AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML](../papers.md#p102)**

**ICML 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p102) · Paper

AutoML-Agent 从自然语言需求中提取数据、任务和约束，检索外部资料并拟定多套方案。数据和模型智能体先模拟数据处理和模型选择，再由操作智能体生成、运行和调试代码。论文分别检验代码能否执行、模型表现如何，以及附加约束如何影响两者。

[![AutoML-Agent: A Multi-Agent LLM Framework for Full-Pipeline AutoML · 图 2](../../assets/papers/P102_fig2.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/trirat25a/trirat25a.pdf#page=4)

> **读图**　图 2　从需求校验、检索规划到数据处理和模型搜索，多个智能体分工形成实现方案。右侧的验证步骤会把不合要求的结果退回修订。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/trirat25a.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/deepauto-ai/automl-agent) · 关联 · [查询与结果验证](#verification)

---

<a id="item-o10"></a>

**[LangChain · SQLDatabaseToolkit](../projects.md#o10)**

项目

LangChain 的 SQLDatabaseToolkit 为智能体提供列出可用表、读取表结构与样例行、检查 SQL 和执行查询四种工具。检查工具把 SQL 和数据库方言交给模型，要求它排查空值处理、连接列等常见错误。执行工具独立接收 SQL，返回结果或数据库报错。遇到未知列时，智能体可重查表结构，修改语句后重试。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/langchain-ai/langchain) · 关联 · [查询与结果验证](#verification)

---

<a id="item-o19"></a>

**[Datus Agent](../projects.md#o19)**

项目

Datus Agent 把表结构、参考 SQL、指标定义和业务规则组织成可检索的知识库，供不同业务域的子智能体生成 SQL、查询指标和制作报表。其中 AskMetrics 优先沿主题树匹配已有指标，核对计算公式与字段含义后选定分组和时间粒度，由 Dosi 编译并执行查询。若现有指标无法回答问题，默认会说明缺口，不自行编写 SQL 补算。

[![Datus Agent · 核心图](../../assets/projects/O19.png)](https://raw.githubusercontent.com/Datus-ai/Datus-agent/b3cfce5dff4d9f97872262e6c2b6b142c80680ad/docs/assets/datus_architecture.svg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Datus-ai/Datus-agent) · 关联 · [查询与结果验证](#verification)

---

<a id="item-o26"></a>

**[APEX-SQL](../projects.md#o26)**

项目

APEX-SQL 在匹配表列和生成 SQL 时都让智能体查询数据库，检验对字段用途和取值格式的假设。模型先把问题拆成不依赖具体表名的计算步骤，再按表并行探查，汇总证据选出所需字段。生成阶段，程序按计划中的关键词匹配 SQL 编写提示，智能体根据查询结果和报错决定继续探查、修改候选或确认答案。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Tencent/APEX-SQL-Project) · 关联 · [查询与结果验证](#verification)

**同页相关资料**

- [ROSE: An Intent-Centered Evaluation Metric for NL2SQL](#item-p37) · ACL 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p37)
- [Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL](#item-p61) · arXiv 2026
- [SQLConsensus: Confidence Estimation in Text-to-SQL from Structural and Execution Agreement](#item-p62) · arXiv 2026
- [CAPER: Clause-Aligned Process Supervision for Text-to-SQL](#item-p65) · arXiv 2026
- [DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping](#item-p66) · NeurIPS 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p66)
- [SQLens: An End-to-End Framework for Error Detection and Correction in Text-to-SQL](#item-p70) · NeurIPS 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p70)
- [Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards](#item-p90) · PVLDB 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p90)
- [Cortex Analyst evaluations](#item-i09) · Snowflake
- [Frontier and Center: Why your data agents need a “wind tunnel”](#item-i19) · Google Cloud
- [Data Agent MNIST](#item-o32)
- [DiagSQL](#item-o36)

[↑ 返回主题导航](#top)

<a id="uncertainty"></a>

## 置信度估计与不确定性处理 · Confidence Estimation & Uncertainty Handling

如何识别证据不足或问题含糊的情况，决定补查、追问还是拒答？

<a id="item-p36"></a>

**[Reliable Text-to-SQL with Adaptive Abstention](../papers.md#p36)**

**PACMMOD (SIGMOD) 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p36) · Paper

当同一个词可能指向不同表或列时，RTS 在选择表和列的过程中识别容易出错的位置。它用共形预测校准语言模型各隐藏层的分类器，汇总预测后定位有疑问的表或列。系统可以暂停作答，也可以请用户确认候选项，再将选中的表和列交给 SQL 生成模型。

[![Reliable Text-to-SQL with Adaptive Abstention · 图 2](../../assets/papers/P36_fig2.png)](https://arxiv.org/pdf/2501.10858#page=2)

> **读图**　图 2 中的 race 有多种解释。三个分支分别展示暂停作答、请用户核实表名，以及让用户从候选项中给出线索。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3709719) · 主主题 · [置信度估计与不确定性处理](#uncertainty)

---

<a id="item-p60"></a>

**[FINCH 2.0: Knowing When Not to Answer in Conversational Financial Text-to-SQL](../papers.md#p60)**

**arXiv 2026** · Paper

FINCH 2.0 用合成金融数据库和多轮对话评测模型何时应生成 SQL、追问或拒答。规划器先固定各轮的正确动作、现象标签和上下文依赖，再由语言模型编写对话，经自动校验和专家抽检。基准分别衡量动作选择、查询结果和扰动前后的一致表现，揭示模型在哪些歧义或跨轮指代下容易直接作答。

[![FINCH 2.0: Knowing When Not to Answer in Conversational Financial Text-to-SQL · 图 1](../../assets/papers/P60_fig1.png)](https://arxiv.org/pdf/2612.14463#page=2)

> **读图**　图 1 按轮次列出对话动作和参考查询。对照用户省略或改写的内容，可以看出哪些条件应从上一轮继承。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.14463) · 主主题 · [置信度估计与不确定性处理](#uncertainty) · [系统评测与可观测性](#evaluation) · [安全、隐私与数据治理](#governance)

---

<a id="item-p62"></a>

**[SQLConsensus: Confidence Estimation in Text-to-SQL from Structural and Execution Agreement](../papers.md#p62)**

**arXiv 2026** · Paper

SQL 即使返回看似合理的结果，也可能误解了问题。SQLConsensus 为原始预测再采样多条查询，统计有多少条复现其执行结果，并只在这些查询之间比较子句结构。系统结合模型逐项核对原始 SQL 与问题的结果给出置信分数，供使用者优先复查低分预测。

[![SQLConsensus: Confidence Estimation in Text-to-SQL from Structural and Execution Agreement · 图 2](../../assets/papers/P62_fig2.png)](https://arxiv.org/pdf/2612.05176#page=9)

> **读图**　图 2 中，只有复现原结果的四条候选进入结构比较。其余候选会影响结果一致性分数，但不参与子句对照。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.05176) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ldi-kyunghee/SQLConsensus) · 主主题 · [置信度估计与不确定性处理](#uncertainty) · [查询与结果验证](#verification)

---

<a id="item-p68"></a>

**[Closing the Reflection Gap: A Free Calibration Bonus for Agentic RL](../papers.md#p68)**

**arXiv 2026** · Paper

RefGRPO 研究智能体获得工具反馈后仍可能错误判断自身答案的反思偏差。训练时将智能体的自我判断与真实任务结果比较，判断一致便获得额外校准奖励，并动态调整奖励权重。该机制不需要额外的奖励模型、模型裁判或人工标注，旨在同时改善任务表现与自我判断的准确性。

[![Closing the Reflection Gap: A Free Calibration Bonus for Agentic RL · 图 1](../../assets/papers/P68_fig1.png)](https://arxiv.org/pdf/2606.14211#page=1)

> **读图**　图 1 的四格把答案对错与自评对错分开。即使查询答错，只要模型准确识别了错误，仍能获得自评奖励。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.14211) · 主主题 · [置信度估计与不确定性处理](#uncertainty)

---

<a id="item-b14"></a>

**[FINCH 2.0](../benchmarks.md#b14)**

评测 · [提出论文 · arXiv 2026](../papers.md#p60)

评测在合成金融数据库上逐轮回放英文对话。模型根据完整库表结构、当前问题和同一话题下的用户前文，提交 SQLite 查询、提出澄清问题或解释拒答原因。追问不会改变后续对话。原题及其所有对抗变体均须选对动作，可回答时查询结果与参考结果按单元格计算的 F₂ 还须达到 0.80，才算该轮通过。整段对话须每轮都通过。

[![FINCH 2.0 · 核心图](../../assets/papers/P60_fig1.png)](https://arxiv.org/pdf/2612.14463#page=2)

[![](../../assets/icons/file.svg) 评测来源](https://arxiv.org/abs/2612.14463) · 主主题 · [置信度估计与不确定性处理](#uncertainty) · [系统评测与可观测性](#evaluation) · [安全、隐私与数据治理](#governance)

---

<a id="item-p82"></a>

**[ABISS: Evaluating Text-to-SQL Systems Through Agent Interaction](../papers.md#p82)**

**arXiv 2026** · Paper

ABISS 面向有歧义或无法回答的自然语言数据库请求，提出八类问题分类，并通过多智能体生成和分阶段校验构建评测样例。智能体与掌握隐藏意图的模拟用户多轮交互，可选择追问、提交 SQL 或说明无法作答的原因。作者发现，模型的重要失误是未能识别歧义便直接作答；获得缺失信息后，SQL 准确率更接近预先提供信息的设置。

[![ABISS: Evaluating Text-to-SQL Systems Through Agent Interaction · 图 2](../../assets/papers/P82_fig2.png)](https://arxiv.org/pdf/2607.23340#page=5)

> **读图**　图 2 左侧构造并验证问题，右侧展示评测时的交互。隐藏意图由模拟用户掌握，系统要通过提问获得所需信息。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2607.23340) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction) · 关联 · [置信度估计与不确定性处理](#uncertainty) · [系统评测与可观测性](#evaluation)

---

<a id="item-b16"></a>

**[ABISS](../benchmarks.md#b16)**

评测 · [提出论文 · arXiv 2026](../papers.md#p82)

ABISS 用基于 BIRD 和 Spider 构造的自然语言问题，测试文本转 SQL 系统能否区分可回答、有歧义和无法回答的问题。系统最多可向模拟用户追问三次。可回答题和歧义题按最终 SQL 的执行结果与用户意图对应的参考结果是否等价计分，允许多返回列。无法回答时须解释原因，由掌握隐藏信息的评审模型多数表决。

[![ABISS · 核心图](../../assets/papers/P82_fig2.png)](https://arxiv.org/pdf/2607.23340#page=5)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction) · 关联 · [置信度估计与不确定性处理](#uncertainty)

**同页相关资料**

- [DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework](#item-p94) · SIGMOD 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p94)
- [Frontier and Center: Why your data agents need a “wind tunnel”](#item-i19) · Google Cloud

[↑ 返回主题导航](#top)

<a id="debugging"></a>

## 错误诊断与修复 · Error Diagnosis & Repair

如何定位错误的连接、遗漏的条件或执行故障，并验证修复是否有效？

<a id="item-p66"></a>

**[DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping](../papers.md#p66)**

**NeurIPS 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p66) · Paper

训练 SQL 诊断模型时，给整段回答同一个奖励可能让正确判断和错误理由一起得到强化。DiagSQL 把回答拆成格式、正误标签、错误类型与理由等片段，分别给对应词元分配奖励，并根据错误共现关系调整评分。验证器输出结构化诊断，供上游模型修订 SQL。

[![DiagSQL: A Diagnostic Validator for Text-to-SQL with Reward Allocation and Co-occurrence Shaping · 图 3](../../assets/papers/P66_fig3.png)](https://neurips.cc/virtual/2026/poster/155455)

> **读图**　图 3 左侧展示验证器怎样把诊断结果交还生成器。右侧将标签、错误类别和理由分别打分，避免正确的标签掩盖错误的解释。

[![](../../assets/icons/file.svg) 论文原文](https://neurips.cc/virtual/2026/poster/155455) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/MrBlankness/DiagSQL) · 主主题 · [错误诊断与修复](#debugging) · [查询与结果验证](#verification)

---

<a id="item-p70"></a>

**[SQLens: An End-to-End Framework for Error Detection and Correction in Text-to-SQL](../papers.md#p70)**

**NeurIPS 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p70) · Paper

SQLens 用于排查能执行却答非所问的 SQL。它从查询计划、数据库元数据和模型对问题的理解中收集可疑子句，用弱监督汇总这些信号并估计查询是否正确。模型每轮优先修复一个关键问题，重新检测后再继续，最后比较原查询与修订版，选出更符合提问的版本。

[![SQLens: An End-to-End Framework for Error Detection and Correction in Text-to-SQL · 图 1](../../assets/papers/P70_fig1.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/c57812dee8acade8c5e385260b2cde28-Paper-Conference.pdf#page=2)

> **读图**　图 1 中，修复器每次处理选择器指出的一项问题，再把新查询送回检测器。最后的审核器决定采用原稿还是修订稿。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html) · 主主题 · [错误诊断与修复](#debugging) · [查询与结果验证](#verification)

---

<a id="item-p71"></a>

**[SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications](../papers.md#p71)**

**NeurIPS 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p71) · Paper

用户报告 SQL 问题时，模型需要根据故障描述和原查询判断哪里出错，并保留用户原意。BIRD-CRITIC 在新数据库环境中重现真实问题，要求修订后的 SQL 通过该任务的全部测试。作者还构建 SIX-GYM，从正确查询反推故障，借助修复计划生成交互轨迹并微调出 BIRD-FIXER。

[![SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications · 图 2](../../assets/papers/P71_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bfbf4ec87e1e331f0b1adc483b53b6b-Paper-Conference.pdf#page=3)

> **读图**　图 2 将用户报告里的故障移入新的数据库环境。问题、错误查询、参考修复和测试随环境一起重写，以便复现并验证同一类错误。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · 主主题 · [错误诊断与修复](#debugging) · [系统评测与可观测性](#evaluation)

---

<a id="item-p116"></a>

**[ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement](../papers.md#p116)**

**KDD 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p116) · Paper

直接让模型重写 SQL 有时会把正确查询改错。ErrorLLM 将问题和表列关系建图，把查询解析为语法树，用合成错误训练检测器，再结合静态检查定位错误节点。系统提取相关子树、表列和示例，按优先级修复，未检出错误时保留原查询。

[![ErrorLLM: Modeling SQL Errors for Text-to-SQL Refinement · 图 2](../../assets/papers/P116_fig2.png)](https://arxiv.org/pdf/2603.03742#page=4)

> **读图**　图 2　左侧用合成样例训练错误标记。右侧示例将 2010 年新加坡大奖赛拆为年份和赛事名称两个条件，并补入按名次排序的子句。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3770855.3818164) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/DEEP-PolyU/ErrorLLM) · 主主题 · [错误诊断与修复](#debugging)

---

<a id="item-p130"></a>

**[SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL](../papers.md#p130)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p130) · Paper

当生成的 SQL 选错字段或遗漏筛选步骤时，仅凭最终语句很难定位哪一步出了错。SHARE 用三个小模型依次把 SQL 转为类似 pandas 的操作序列、核对表列引用，再结合问题修正操作逻辑。原生成模型根据修订后的序列重写 SQL，作者在四个跨库查询基准上评测单轮修订的效果。

[![SHARE: An SLM-based Hierarchical Action CorREction Assistant for Text-to-SQL · 图 2](../../assets/papers/P130_fig2.png)](https://aclanthology.org/2025.acl-long.552.pdf#page=3)

> **读图**　图 2　左侧展示如何通过回译、掩码与错误扰动构造训练样本。右侧展示三个小模型如何依次展开操作、修正表列与调整逻辑，再把修订后的操作序列反馈给 SQL 生成模型。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.552/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/quge2023/SHARE) · 主主题 · [错误诊断与修复](#debugging)

---

<a id="item-o36"></a>

**[DiagSQL](../projects.md#o36)**

项目

DiagSQL 训练专用模型诊断自然语言转 SQL 时的语义错误。模型结合问题、辅助证据、库表结构和 SQL 执行反馈判断正误，列出错误类型与理由，供 GPT-4o 改写查询。训练时将标签和各项错误的奖励分配给诊断文本中的对应片段，再按错误子类的共现关系调整奖惩。项目分别评测诊断标签准确率和改写前后的查询执行准确率。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/MrBlankness/DiagSQL) · 主主题 · [错误诊断与修复](#debugging) · [查询与结果验证](#verification)

---

<a id="item-b22"></a>

**[BIRD-CRITIC](../benchmarks.md#b22)**

评测 · [提出论文 · NeurIPS 2025](../papers.md#p71) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p71)

模型根据用户的问题描述、数据库结构和有缺陷的 SQL，提交修复后的 SQL。论文比较了直接作答和调用工具或执行 SQL、根据反馈调试的方式。评测脚本按题检查查询结果、数据库状态变化或用户指定的写法，优化题还会检查执行计划。成功率按通过该题全部测试的任务占比计算。公开数据不含参考解和测试用例，复评需另行申请。

[![BIRD-CRITIC · 核心图](../../assets/papers/P71_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bfbf4ec87e1e331f0b1adc483b53b6b-Paper-Conference.pdf#page=3)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/bird-bench/BIRD-CRITIC-1) · 主主题 · [错误诊断与修复](#debugging)

---

<a id="item-p27"></a>

**[QBridge: Bridging Natural Language and SQL via Gold Query Rewriting](../papers.md#p27)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p27) · Paper

QBridge 在用户问题和 SQL 之间加入一种称为 Gold Query 的结构化改写。训练时，教师模型根据参考 SQL 构造并验证改写，再训练小模型从用户问题生成这种表示。推理时，系统先核查改写，再生成 SQL，并结合执行反馈和语义一致性检查修订查询。

[![QBridge: Bridging Natural Language and SQL via Gold Query Rewriting · 图 1](../../assets/papers/P27_fig1.png)](https://aclanthology.org/2026.acl-long.402.pdf#page=4)

> **读图**　图 1 上半部用参考 SQL 训练改写器。下半部展示上线后的路径，系统会先检查改写，再据此生成查询。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.402/) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p28"></a>

**[SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes](../papers.md#p28)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p28) · Paper

仅看表结构，模型很难判断问题中的名称对应哪一列、库里如何拼写。SDE-SQL 先执行辅助 SQL，分别试查目标列和单个条件，再检查多条件组合，依据返回数据生成查询。若查询能执行却返回空集，模型会拆开子查询定位问题，再试查替代条件并修订 SQL。

[![SDE-SQL: Enhancing Text-to-SQL Generation in Large Language Models via Self-Driven Exploration with SQL Probes · 图 1](../../assets/papers/P28_fig1.png)](https://aclanthology.org/2026.acl-long.116.pdf#page=2)

> **读图**　图 1 的两轮辅助查询先核实单项条件，再检查组合条件。执行状态决定接下来要修复报错还是排查空结果。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.116/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Lancelot-Xie/SDE-SQL) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p54"></a>

**[ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration](../papers.md#p54)**

**arXiv 2025** · Paper

面对包含大量相似表和嵌套字段的数据库，ReFoRCE 先合并相似表的结构说明，必要时再筛选相关表。模型并行生成多条 SQL，依据执行反馈修正后对结果投票。若最高票并列，智能体才额外查询字段的类型和取值，再生成候选并投票决定答案。

[![ReFoRCE: A Text-to-SQL Agent with Self-Refinement, Consensus Enforcement, and Column Exploration · 图 1](../../assets/papers/P54_fig1.png)](https://arxiv.org/pdf/2502.00675#page=2)

> **读图**　图 1 的港口例子中，首轮投票未能选出答案。系统随后检查列值，修正候选并重新投票，额外探查由平票触发。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2502.00675) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/Snowflake-Labs/ReFoRCE) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p56"></a>

**[MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL](../papers.md#p56)**

**COLING 2025** · Paper

复杂问题涉及多步计算，过长的数据库模式还会把无关列带入 SQL。MAC-SQL 在模式过长时先筛选相关表和字段，再把问题拆成子问题，逐步合成查询。修正智能体调用 SQLite 检查查询并根据反馈改写错误 SQL。作者还用三个角色的指令样本微调 Code Llama，得到 SQL-Llama。

[![MAC-SQL: A Multi-Agent Collaborative Framework for Text-to-SQL · 图 2](../../assets/papers/P56_fig2.png)](https://aclanthology.org/2025.coling-main.36.pdf#page=2)

> **读图**　图 2 中，Selector 控制输入规模，Decomposer 组合子查询，Refiner 再利用数据库反馈改写生成结果。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.coling-main.36/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/wbbeyourself/MAC-SQL) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p65"></a>

**[CAPER: Clause-Aligned Process Supervision for Text-to-SQL](../papers.md#p65)**

**arXiv 2026** · Paper

查询执行结果只能说明整条 SQL 是否答对，很难据此找出出错的子句。CAPER 在语法树上给正确查询注入错误，也尝试修复失败查询中最早出现偏差的子句，用这些改动构造子句级偏好数据。训练出的 CAPER-9B 能定位可疑子句，为生成模型提供过程奖励，也能给候选查询排序。

[![CAPER: Clause-Aligned Process Supervision for Text-to-SQL · 图 2](../../assets/papers/P65_fig2.png)](https://arxiv.org/pdf/2606.03327#page=3)

> **读图**　图 2 从成功与失败轨迹提取子句级信号。训练出的奖励模型评价中间步骤，执行结果则负责评价整条查询。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2606.03327) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/banrichard/RL-NL2SQL) · 关联 · [错误诊断与修复](#debugging) · [查询与结果验证](#verification)

---

<a id="item-p67"></a>

**[BIRD-RL: Scaling Agentic Reinforcement Learning over Stateful Data-Centric Environments](../papers.md#p67)**

**arXiv 2026** · Paper

BIRD-RL 研究如何在数据库状态会随操作改变的环境中训练智能体。系统采用轨迹级持久执行基础设施，在隔离不同训练轨迹数据库状态的同时安全复用数据库副本，并通过四阶段强化学习课程交替训练基础推理和基于交互反馈的探索能力。作者在 BIRD-CRITIC 等任务上评测 SQL 调试和生成能力。

[![BIRD-RL: Scaling Agentic Reinforcement Learning over Stateful Data-Centric Environments · 图 1](../../assets/papers/P67_fig1.png)](https://arxiv.org/pdf/2610.29426#page=2)

> **读图**　图 1 左侧逐步引入交互训练，右侧说明数据库副本如何分配和恢复。同一轨迹可以观察自己的改动，后续轨迹从恢复后的状态开始。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2610.29426) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/bird-bench/BIRD-RL) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p88"></a>

**[CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL](../papers.md#p88)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p88) · Paper

CHASE-SQL 先从数据库检索与问题相关的取值，再分别按子问题分解、查询执行计划和按题合成的示例生成候选 SQL。修复模块根据执行反馈改写候选，训练过的选择模型逐对判断哪条更符合问题，再汇总比较结果。作者在 BIRD 开发集上对照了这种选择方式与按执行结果投票的差异。

[![CHASE-SQL: Multi-Path Reasoning and Preference Optimized Candidate Selection in Text-to-SQL · 图 1](../../assets/papers/P88_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/974ff7b5bf08dbf9400b5d599a39c77f-Paper-Conference.pdf#page=3)

> **读图**　图 1　三条生成路径共用检索到的取值。修复模块处理候选的执行问题，选择器比较修订后的 SQL，给出最终查询。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/974ff7b5bf08dbf9400b5d599a39c77f-Abstract-Conference.html) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p93"></a>

**[DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction](../papers.md#p93)**

**NeurIPS 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p93) · Paper

DIN-SQL 先识别问题涉及的表、字段和取值，再将查询分为简单、复杂但不嵌套、复杂且嵌套三类。不同类别使用不同示例和生成步骤，嵌套问题先求解子问题，最后由模型检查并修正 SQL。作者在 Spider 和 BIRD 上评测执行结果，并逐一移除模块考察各步骤的影响。

[![DIN-SQL: Decomposed In-Context Learning of Text-to-SQL with Self-Correction · 图 2](../../assets/papers/P93_fig2.png)](https://papers.neurips.cc/paper_files/paper/2023/file/72223cc66f63ca1aa59edaec1b3670e6-Paper-Conference.pdf#page=4)

> **读图**　图 2　字段匹配的结果进入分类与分解模块。三条生成路径对应三类查询，最后汇合到同一个纠错步骤。

[![](../../assets/icons/file.svg) 论文原文](https://papers.neurips.cc/paper_files/paper/2023/hash/72223cc66f63ca1aa59edaec1b3670e6-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/MohammadrezaPourreza/Few-shot-NL2SQL-with-prompting) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p104"></a>

**[Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation](../papers.md#p104)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p104) · Paper

MegaTran 处理用户只给出少量输入输出示例、转换规则不完整的场景。轻量模型先识别转换类型，补充任务说明，再由更大的模型生成代码。执行器用示例检查代码，出错时反馈修复建议，必要时检索相关库的文档。论文比较了不同数据转换任务的正确率和模型调用成本。

[![Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation · 图 4](../../assets/papers/P104_fig4.png)](https://www.vldb.org/pvldb/vol18/p2371-tang.pdf#page=5)

> **读图**　图 4　图中展开了代码生成阶段。生成的程序先接受测试，未通过时可根据错误反馈修改代码，或把相关文档补入提示后重试。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3742728.3742734) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/megatran) · 关联 · [错误诊断与修复](#debugging) · [成本与执行效率](#efficiency)

---

<a id="item-p106"></a>

**[Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL](../papers.md#p106)**

**Findings of ACL 2026** · Paper

Memo-SQL 将问题分别按实体、嵌套层次和关系操作拆解，逐步执行子查询并检查结果。合成完整 SQL 后，系统用问题和查询骨架检索过去的错误、正确写法及修复建议，据此修改候选，再按不同解法的一致性选择结果。整个过程无需微调模型。

[![Memo-SQL: Structured Decomposition and Experience-Driven Self-Correction for Training-Free NL2SQL · 图 2](../../assets/papers/P106_fig2.png)](https://aclanthology.org/2026.findings-acl.253.pdf#page=3)

> **读图**　图 2　左侧展示三种分解路径，中间通过执行反馈修订子查询，右侧先组合完整查询，再用历史修复案例逐条校正。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.findings-acl.253/) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p121"></a>

**[nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow](../papers.md#p121)**

**ACL 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p121) · Paper

用户想按产品统计投诉量并绘制柱状图时，产品名和投诉记录可能分属两张表。nvAgent 先筛选表列、解释连接关系，再用可视化查询语言（VQL）搭出图表和查询骨架，填入字段、连接条件与分组规则。验证智能体将 VQL 转为 Python 执行，出错时把信息交回规划智能体修改 VQL，成功后输出图表。

[![nvAgent: Automated Data Visualization from Natural Language via Collaborative Agent Workflow · 图 2](../../assets/papers/P121_fig2.png)](https://aclanthology.org/2025.acl-long.960.pdf#page=3)

> **读图**　图 2　图中按产品统计投诉量。处理智能体根据产品编号关联产品表和投诉表，规划智能体生成柱状图查询，验证智能体执行代码并将错误反馈给规划智能体。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-long.960/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/geliang0114/nvAgent) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-p129"></a>

**[ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL](../papers.md#p129)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p129) · Paper

ROUTE 研究如何让小型开源模型在生成 SQL 时减少选错表列和写错子句的情况。作者从问题与 SQL 配对中构建四类训练样本，让同一个模型学习表列匹配、查询生成、纠错与续写。推理时，模型合并直接选出的表列与初稿引用的表列，生成并检查查询，对涉及三张及以上表的查询再尝试截断续写。

[![ROUTE: Robust Multitask Tuning and Collaboration for Text-to-SQL · 图 1](../../assets/papers/P129_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/212b143b5a5d6b88feb0fb1441b9756e-Paper-Conference.pdf#page=3)

> **读图**　图 1　左侧将过滤和合成后的样例用于四项任务的联合微调。右侧展示从表列匹配到查询纠错的流程，涉及超过两张表的查询还进入续写分支。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/212b143b5a5d6b88feb0fb1441b9756e-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/D2I-ai/Route) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-i06"></a>

**[Use Ontology as context in Fabric data agent](../reports.md#i06)**

报告 · Microsoft

用户按业务术语提问时，Fabric 数据智能体通过只读本体中的实体、同义词和绑定关系定位底层数据源，生成 SQL、KQL 或 DAX，由数据源按提问者权限执行。若查询选错表，可将运行步骤中的查询与下载的本体上下文对照，检查实体映射。共享定义需在本体中修改，刷新后再测试。

[![Use Ontology as context in Fabric data agent · 核心图](../../assets/reports/I06.png)](https://learn.microsoft.com/en-us/fabric/data-science/media/data-agent-ontology-as-context/view-run-steps.png)

[![](../../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources) · 关联 · [错误诊断与修复](#debugging)

---

<a id="item-i11"></a>

**[Inside OpenAI’s in-house data agent](../reports.md#i11)**

报告 · OpenAI

相似数据表可能只在流量范围上有差别，单看字段和历史查询很难选对。OpenAI 的内部数据智能体用 Codex 追溯建表代码，每天将提取的口径、表使用记录和专家注释合并建索引。分析时按需检索，遇到意外空结果就检查连接和筛选条件，修正后重试。团队用人工编写的参考 SQL 及其执行结果持续检查回归。

[![Inside OpenAI’s in-house data agent · 核心图](../../assets/reports/I11.png)](https://images.ctfassets.net/kftzwdyauwt9/1ZQ17A7DpqoQwM5FY5mPQb/db3ec91b07b5c4760d212fb918df53f7/oai_in-house_data_agent_How_it_works_desktop-light.svg?w=1800&fm=png)

[![](../../assets/icons/file.svg) 报告原文](https://openai.com/index/inside-our-in-house-data-agent/) · [中文原文](https://openai.com/zh-Hans-CN/index/inside-our-in-house-data-agent/) · 关联 · [错误诊断与修复](#debugging) · [系统评测与可观测性](#evaluation) · [安全、隐私与数据治理](#governance)

---

<a id="item-o07"></a>

**[PandasAI](../projects.md#o07)**

项目

PandasAI 让用户用自然语言查询一个或多个数据框并生成图表。模型根据表信息和问题编写 Python 代码，按提示用 SQL 完成关联、分组和聚合。程序检查代码中是否调用指定的查询函数，对普通数据框用 DuckDB 执行查询。若执行或解析结果时报错，系统会把代码和异常信息交回模型修改，在重试次数内重新执行。

[![PandasAI · 核心图](../../assets/projects/O07.png)](https://raw.githubusercontent.com/Sinaptik-AI/pandas-ai/bbbb771d31062d81f6fa19bafb40620d5cbe48f4/assets/histogram-chart.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/Sinaptik-AI/pandas-ai) · 关联 · [错误诊断与修复](#debugging)

**同页相关资料**

- [InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks](#item-p11) · ICML 2024 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p11)
- [PV-SQL: Synergizing Database Probing and Rule-based Verification for Text-to-SQL Agents](#item-p34) · Findings of ACL 2026
- [GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL](#item-p35) · ACL 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p35)
- [A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark](#item-p75) · arXiv 2026
- [DeepEye-SQL: A Software-Engineering-Inspired Text-to-SQL Framework](#item-p94) · SIGMOD 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p94)
- [Table-Critic: A Multi-Agent Framework for Collaborative Criticism and Refinement in Table Reasoning](#item-p131) · ACL 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p131)

[↑ 返回主题导航](#top)

<a id="governance"></a>

## 安全、隐私与数据治理 · Security, Privacy & Data Governance

如何限制数据和工具访问、保护敏感信息，并审计智能体的操作？

<a id="item-p69"></a>

**[Be CARE-ful with Text-to-SQL Benchmarks](../papers.md#p69)**

**NeurIPS 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p69) · Paper

数据库智能体即使返回了正确结果，也可能忽略并发修改、超越权限、破坏业务规则或占用过多资源。CAREFUL 在可复现的数据库环境中设置这四类任务，记录用户、智能体与数据库之间的完整交互。评测器检查操作结果、数据库状态、运行时间和后续核验回答，分别报告全部要求都满足的任务比例和可获部分分数的综合得分。

[![Be CARE-ful with Text-to-SQL Benchmarks · 图 1](../../assets/papers/P69_fig1.png)](https://neurips.cc/virtual/2026/poster/139633)

> **读图**　图 1 上半部对照已有评测的覆盖范围。下半部沿整段交互检查约束，再分别统计完全通过的任务和只满足部分要求的任务。

[![](../../assets/icons/file.svg) 论文原文](https://neurips.cc/virtual/2026/poster/139633) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/haonanw98/careful-bench) · 主主题 · [安全、隐私与数据治理](#governance) · [系统评测与可观测性](#evaluation) · [成本与执行效率](#efficiency)

---

<a id="item-p132"></a>

**[Benchmarking Text-to-SQL under Role-Based Access Control](../papers.md#p132)**

**PACMMOD 2026 · SIGMOD 2027** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p132) · Paper

同一个问题交给不同岗位的用户，有人可以查询，有人应被拒绝。研究者依据数据库结构生成角色和权限，经人工复核后，将每道题与各角色配对，解析参考 SQL 涉及的表、列和操作来确定授权状态。评测分别检查查询结果、权限违规和误拒，并比较向模型展示全部库结构与仅展示授权部分的差异。

[![Benchmarking Text-to-SQL under Role-Based Access Control · 图 1](../../assets/papers/P132_fig1.png)](https://arxiv.org/pdf/2607.22115#page=3)

> **读图**　图 1　左侧从数据库结构生成角色和策略，并依据参考 SQL 为角色与问题的组合标注授权状态。右侧收集模型的查询或拒绝响应，分开统计执行正确性与权限合规性。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3837098) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/2020dfff/RBAC-Text2SQL-Benchmark) · 主主题 · [安全、隐私与数据治理](#governance) · [系统评测与可观测性](#evaluation)

---

<a id="item-i25"></a>

**[Creating AI agent solutions for warehouse data access and security](../reports.md#i25)**

报告 · Meta

跨团队探索数据时，用户往往只需查看少量记录，按团队角色审批却难以判断这次访问的用途。Meta 让使用方智能体结合近期活动、个人资料和查询形式推断任务，所有方智能体据此查阅表列说明与操作规程，给出预览决定及理由。系统按每日访问额度和风险规则约束预览，并用历史请求做每日回归评测。

[![Creating AI agent solutions for warehouse data access and security · 核心图](../../assets/reports/I25.png)](https://engineering.fb.com/wp-content/uploads/2025/07/image12.png)

[![](../../assets/icons/file.svg) 报告原文](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/) · 主主题 · [安全、隐私与数据治理](#governance) · [系统评测与可观测性](#evaluation)

---

<a id="item-b15"></a>

**[CAREFUL](../benchmarks.md#b15)**

评测 · [提出论文 · NeurIPS 2026](../papers.md#p69) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p69)

智能体接收自然语言请求，可在操作预算内查阅表结构和规则、执行只读 SQL、向模拟用户追问，最后提交查询、写入数据或拒绝违规请求。评测覆盖并发更新、访问控制、数据完整性与执行效率，逐项核对操作、数据库终态、耗时和后续问答。每个请求的必检项全部合格才算任务通过，另按权重计算部分得分。并发事件按预设时点触发。

[![](../../assets/icons/github.svg) 评测来源](https://github.com/haonanw98/careful-bench) · 主主题 · [安全、隐私与数据治理](#governance) · [成本与执行效率](#efficiency) · [系统评测与可观测性](#evaluation)

---

<a id="item-p52"></a>

**[Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs](../papers.md#p52)**

**arXiv 2026** · Paper

企业限制直接访问数据库时，Analytic Agent 通过已有分析 API 回答指标查询和趋势分析问题。它从用户有权访问的组织目录中匹配团队或部门，选择接口，用日期函数处理时间范围，再构造和校验请求。系统将返回值整理成表格，按需生成图表，并按企业策略隐藏敏感信息。

[![Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs · 图 2](../../assets/papers/P52_fig2.png)](https://arxiv.org/pdf/2605.21027#page=2)

> **读图**　图 2 中，请求校验失败会退回接口选择步骤。通过校验的请求才会进入取数与绘图流程。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2605.21027) · 关联 · [安全、隐私与数据治理](#governance)

---

<a id="item-i05"></a>

**[Add and configure data sources in Fabric data agent](../reports.md#i05)**

报告 · Microsoft

Microsoft Fabric Data Agent 最多可组合五个数据源。指南按六类来源说明如何选源、限定查询范围和配置示例。SQL 服务按向量相似度检索问句与 SQL 示例，辅助生成 T-SQL。Power BI 语义模型的预览配置则允许在问题匹配时直接运行预写的 DAX。使用本体时，智能体依据实体绑定定位底层来源，由该来源按提问者权限执行查询。

[![](../../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) · 关联 · [安全、隐私与数据治理](#governance)

---

<a id="item-i12"></a>

**[Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions](../reports.md#i12)**

报告 · Anthropic

Slack 用户往往只看到一两个数字，难以察觉指标口径已变。Anthropic 让 Claude Tag 每次会话重读数据仓库项目中的技能文件，按团队约定做漏斗分析或预测，并检索同期故障记录解释指标波动。团队限制共享服务账号可读的表和列，按业务域跟踪经语义层查询的比例，借此发现过时的技能或尚未覆盖的问题。

[![Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions · 核心图](../../assets/reports/I12.png)](https://assets.claude.com/6b2efdbb4fb54c3220f5c57ab7db76ec0e2fdf38.png)

[![](../../assets/icons/file.svg) 报告原文](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions) · 关联 · [安全、隐私与数据治理](#governance) · [系统评测与可观测性](#evaluation)

---

<a id="item-i21"></a>

**[Now everyone can put data to work](../reports.md#i21)**

报告 · OpenAI

ChatGPT Work 的 Data agent 让业务人员在对话中追查指标变化。它结合获准连接的数据源和企业文档，借助 dbt、已有 BI 看板等提供的指标定义和数据关系解释结果，查询沿用连接账户的表、行、列权限。用户可追问并查看证据，把分析转成团队能编辑、刷新和共享的交互式看板。

[![](../../assets/icons/file.svg) 报告原文](https://openai.com/index/put-data-to-work/) · 关联 · [安全、隐私与数据治理](#governance)

---

<a id="item-o05"></a>

**[Vanna（原仓库已归档）](../projects.md#o05)**

项目

Vanna 2.0 让应用沿用已有登录身份提供自然语言查数。工具注册表按用户组筛选模型可见的工具，执行前再核验权限。模型生成 SQL 后，查询工具把非空 SELECT 结果制成表格，另存 CSV 供绘图工具读取，只将预览和文件名交给模型。工具授权与行级过滤需分开处理，随附的 SQLite 执行器直接执行传入的 SQL。

[![Vanna（原仓库已归档） · 核心图](../../assets/projects/O05.png)](https://raw.githubusercontent.com/vanna-ai/vanna/365d0617c1a4567ffee1b19b40c27feb4206bfcf/img/architecture.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/vanna-ai/vanna) · 关联 · [安全、隐私与数据治理](#governance)

---

<a id="item-o12"></a>

**[Cube](../projects.md#o12)**

项目

Cube Core 将指标、维度、表间关联和访问规则写入共享语义模型，BI 工具、应用和智能体可通过 SQL、REST 或 GraphQL 复用同一套业务定义。处理 REST 查询时，编译器根据度量能否累加、维度是否齐全和时间粒度是否兼容，判断能否从预聚合表计算结果，再生成 SQL 和参数交给执行层。

[![Cube · 核心图](../../assets/projects/O12.png)](https://raw.githubusercontent.com/cube-js/cube/f792d845370a8d629d4065db44fc01d59e5433ef/.github/assets/cube-core-schema.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/cube-js/cube) · 关联 · [安全、隐私与数据治理](#governance) · [成本与执行效率](#efficiency)

---

<a id="item-o18"></a>

**[DataFoundry / DataGallery DataAgent](../projects.md#o18)**

项目

DataFoundry 是面向多源数据分析的工作台。智能体先查看表结构，再由 Data Gateway 检查并执行只读 SQL。后端保存运行事件、SQL 审计记录和结果表，用户可以从检查点分支，保留原分析路径。选中表格局部追问时，后端核对会话，从结果预览中提取所选行列，连同列名和预览行数交给模型。

[![DataFoundry / DataGallery DataAgent · 核心图](../../assets/projects/O18.png)](https://raw.githubusercontent.com/datagallery-ai/DataAgent/5cf7d364e2eddf69f84a1ac2eb0a606e069c67a4/docs/assets/readme/runtime-flow.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/datagallery-ai/DataAgent) · 关联 · [安全、隐私与数据治理](#governance)

**同页相关资料**

- [Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](#item-p59) · arXiv 2026
- [FINCH 2.0: Knowing When Not to Answer in Conversational Financial Text-to-SQL](#item-p60) · arXiv 2026
- [Inside OpenAI’s in-house data agent](#item-i11) · OpenAI
- [New AI agent observability and governance across BigQuery and Looker](#item-i18) · Google Cloud
- [FINCH 2.0](#item-b14)

[↑ 返回主题导航](#top)

<a id="efficiency"></a>

## 成本与执行效率 · Cost & Execution Efficiency

如何衡量并降低查询延迟、模型调用费用和数据库资源消耗？

<a id="item-p08"></a>

**[Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](../papers.md#p08)**

**NeurIPS 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p08) · Paper

BIRD 用真实数据库中的问题检验模型能否生成结果正确、执行高效的 SQL。题目要求模型处理带单位或格式不一致的字段值，并利用随题提供的领域知识。作者分别比较查询结果和执行耗时，用两项指标衡量模型在大型数据库上的表现。

[![Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs · 图 2](../../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

> **读图**　图 2 将提问与编写 SQL 分给不同的标注者。两组人都要先通过各自的培训考核，才进入正式标注。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/AlibabaResearch/DAMO-ConvAI/tree/main/bird) · 关联 · [成本与执行效率](#efficiency) · [系统评测与可观测性](#evaluation)

---

<a id="item-p10"></a>

**[Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation](../papers.md#p10)**

**PVLDB 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p10) · Paper

作者在相同数据集上比较了表结构怎样写进提示、怎样挑选示例，以及示例长度与执行准确率的关系。基于这些实验，DAIL-SQL 用建表语句描述目标数据库，结合问题相似度和预测 SQL 的结构挑选示例。示例只保留问题和 SQL，以减少提示长度。

[![Text-to-SQL Empowered by Large Language Models: A Benchmark Evaluation · 图 7](../../assets/papers/P10_fig7.png)](https://arxiv.org/pdf/2308.15363#page=12)

> **读图**　图 7 的横轴是平均提示长度，纵轴是执行准确率。同一面板内，越靠左上方的配置用越短的提示取得越高的准确率。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3641204.3641221) · 关联 · [成本与执行效率](#efficiency)

---

<a id="item-p33"></a>

**[When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL](../papers.md#p33)**

**EMNLP 2026** · Paper

交互式查询中的业务阈值、字段含义和用户意图散落在不同来源，过早提交 SQL 会把有限的交互预算花在反复试错上。PASCAL 根据缺失信息的需求程度和获取成本，先提供数据库结构、检索知识库，再向用户确认剩余歧义。重复报错会触发换源或追问，后续问题可复用上一阶段的证据和成功查询。

[![When the Bottleneck Shifts: Diagnosing and Closing Information Gaps in Interactive Text-to-SQL · 图 2](../../assets/papers/P33_fig2.png)](https://aclanthology.org/2026.emnlp-main.465.pdf#page=4)

> **读图**　图 2 中，控制器既决定下一步从哪里取证，也保留成功的查询。用户追问时，已有查询可成为新一轮的起点。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.465/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/authurlord/PASCAL_Release) · 关联 · [成本与执行效率](#efficiency)

---

<a id="item-p45"></a>

**[Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS](../papers.md#p45)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p45) · Paper

LOTUS 将筛选、连接、排序和聚合等数据库操作扩展为可接受自然语言条件的语义算子。每个算子以高质量参考算法定义预期行为，优化器在满足统计准确性要求的前提下选择成本更低的实现。作者展示了多种算子的加速方法；其准确性保证针对单个算子与参考算法的一致程度，而非整条查询的最终正确性。

[![Semantic Operators and Their Optimization: Enabling LLM-Based Data Processing with Accuracy Guarantees in LOTUS · 图 1](../../assets/papers/P45_fig1.png)](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf#page=2)

> **读图**　图 1 先检索相关论文，再按摘要中的基线比较筛选，最后汇总入选摘要。筛选条件决定哪些论文会进入最终综述。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/lotus-data/lotus) · 关联 · [成本与执行效率](#efficiency)

---

<a id="item-p48"></a>

**[Text-to-SQL in the Era of Large Language Models: A Survey of Reasoning-Centric and Efficiency-Centric Approaches](../papers.md#p48)**

**Electronics 2026** · Paper

这篇综述按研究目标将大模型 Text-to-SQL 方法分为两类。一类改进问题理解、表列匹配、候选搜索和验证，另一类研究如何在数据、算力或部署约束下获得和使用这些能力。作者对照文献中的准确率和资源报告，说明比较系统时应核对模型、数据划分、候选预算以及是否计入重试和验证开销。

[![Text-to-SQL in the Era of Large Language Models: A Survey of Reasoning-Centric and Efficiency-Centric Approaches · 图 4](../../assets/papers/P48_fig4.png)](https://mdpi-res.com/d_attachment/electronics/electronics-15-05003/article_deploy/electronics-15-05003.pdf#page=11)

> **读图**　图 4 左侧按推理任务组织方法，右侧按资源开销组织方法。对照两侧可同时考察候选搜索的收益和计算代价。

[![](../../assets/icons/file.svg) 论文原文](https://www.mdpi.com/2079-9292/15/21/5003) · 关联 · [成本与执行效率](#efficiency) · [系统评测与可观测性](#evaluation)

---

<a id="item-p75"></a>

**[A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark](../papers.md#p75)**

**arXiv 2026** · Paper

企业系统把工单等对象存成嵌套字段，并通过多种关系连接，生成 SQL 时容易漏表或重复计数。作者构建 DevRev NL2SQL 基准，并设计每次只生成一条候选 SQL 的智能体。它按需读取子字段信息，执行前检查连接和聚合粒度，失败后根据错误类型与尝试记录补查表结构或修正查询。

[![A Cost-Aware Agentic Architecture for NL-to-SQL over Nested Enterprise Schemas, with a New Benchmark · 图 1](../../assets/papers/P75_fig1.png)](https://arxiv.org/pdf/2609.04641#page=5)

> **读图**　图 1 先区分离线目录整理和在线生成。沿在线流程的反馈箭头，可以看出哪些错误需要重新读取更多字段信息。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2609.04641) · 关联 · [成本与执行效率](#efficiency) · [错误诊断与修复](#debugging)

---

<a id="item-p95"></a>

**[You Only Read Once (YORO): Learning to Internalize Database Knowledge for Text-to-SQL](../papers.md#p95)**

**NAACL 2025** · Paper

YORO 把理解目标数据库的工作移到训练阶段。它根据表结构和实际取值合成问句与 SQL，训练面向特定数据库的模型。推理时只提供数据库标识和问题，模型从参数中调用学到的表列知识。作者在 Spider、KaggleDBQA 和 BIRD 上比较了这种做法与每次输入表结构的差异。

[![You Only Read Once (YORO): Learning to Internalize Database Knowledge for Text-to-SQL · 图 2](../../assets/papers/P95_fig2.png)](https://aclanthology.org/2025.naacl-long.94.pdf#page=3)

> **读图**　图 2　左侧用合成数据训练数据库专家，回答时只需传入库标识与问题。右侧对照流程在每次提问时都检索取值并序列化表结构。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.naacl-long.94/) · 关联 · [成本与执行效率](#efficiency)

---

<a id="item-p100"></a>

**[Palimpzest: Optimizing AI-Powered Analytics with Declarative Query Processing](../papers.md#p100)**

**CIDR 2025** · Paper

Palimpzest 让开发者声明要从文本和图像中提取哪些字段、按什么条件过滤。系统把查询编译为逻辑计划，再为各个算子尝试不同模型、提示或生成的代码。它在样本上试跑候选方案，根据实测费用、耗时和质量估计选择执行计划。论文用房源检索展示不同约束下的选择。

[![Palimpzest: Optimizing AI-Powered Analytics with Declarative Query Processing · 图 1](../../assets/papers/P100_fig1.png)](https://www.vldb.org/cidrdb/papers/2025/p12-liu.pdf#page=2)

> **读图**　图 1　声明式程序经过编译和计划生成后，系统抽样运行候选计划，结合用户约束选出方案并返回关系表。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/cidrdb/papers/2025/p12-liu.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/palimpzest) · 关联 · [成本与执行效率](#efficiency)

---

<a id="item-p119"></a>

**[QUEST: Query Optimization in Unstructured Document Analysis](../papers.md#p119)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p119) · Paper

在法律文书等文本上执行查询时，同一属性在不同文档中的抽取成本可能差异很大。QUEST 先用文档摘要筛选来源，再从样本文档中找到包含目标属性的片段，用这些示例检索其他文档中的证据。执行时，系统逐篇估计抽取成本，结合条件通过率安排过滤顺序，并把连接条件转为可提前执行的过滤操作，减少无效抽取。

[![QUEST: Query Optimization in Unstructured Document Analysis · 图 1](../../assets/papers/P119_fig1.png)](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf#page=4)

> **读图**　图 1　上层展示文档与片段两级索引，中层从样本文档提取属性证据以检索相关片段。下层展示如何逐篇调整过滤顺序，以及将连接转化为过滤的过程。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/qiyandeng/QUEST) · 关联 · [成本与执行效率](#efficiency)

---

<a id="item-o13"></a>

**[DocETL](../projects.md#o13)**

项目

DocETL 让用户用提示词和输出字段定义文档处理流程。例如，map 调用模型逐条为工单标注类别和优先级，reduce 按类别分组，再让模型根据组内原文生成摘要。用户还可调用 MOAR 优化器，按自定义指标和调用成本比较改换模型、重写提示词或拆分算子的方案，再执行选定的流程。

[![DocETL · 核心图](../../assets/projects/O13.png)](https://raw.githubusercontent.com/ucbepic/docetl/e2aa4caccef6753fc06e4db9eaa923c0ad4b77e1/docs/assets/docetl-overview.svg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/ucbepic/docetl) · 关联 · [成本与执行效率](#efficiency)

---

<a id="item-b04"></a>

**[BIRD](../benchmarks.md#b04)**

评测 · [提出论文 · NeurIPS 2023](../papers.md#p08) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p08)

BIRD 要求模型根据单轮自然语言问题和数据库结构生成可执行的 SQL。模型需处理格式不统一的字段值，原论文分别测试提供和不提供外部知识提示的情形。执行准确率（EX）统计预测查询与参考查询在给定数据库上结果集相同的题目比例。原版 VES 仅对结果正确的查询按相对耗时计分，官网后续测试改用 R-VES。

[![BIRD · 核心图](../../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

[![](../../assets/icons/file.svg) 评测来源](https://bird-bench.github.io/) · 关联 · [成本与执行效率](#efficiency)

**同页相关资料**

- [Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL](#item-p64) · arXiv 2026
- [Be CARE-ful with Text-to-SQL Benchmarks](#item-p69) · NeurIPS 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p69)
- [PExA: Parallel Exploration Agent for Complex Text-to-SQL](#item-p77) · ACL 2026
- [Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation](#item-p104) · PVLDB 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p104)
- [The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents](#item-i16) · ClickHouse
- [New AI agent observability and governance across BigQuery and Looker](#item-i18) · Google Cloud
- [Cube](#item-o12)
- [CAREFUL](#item-b15)

[↑ 返回主题导航](#top)

<a id="evaluation"></a>

## 系统评测与可观测性 · System Evaluation & Observability

如何设计评测集和评分规则，并在运行中追踪性能变化与失败原因？

<a id="item-p37"></a>

**[ROSE: An Intent-Centered Evaluation Metric for NL2SQL](../papers.md#p37)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p37) · Paper

预测 SQL 与参考 SQL 的执行结果可能碰巧一致，也可能因问题有多种合理解释而不同。ROSE 在结果不同时先让模型独立判断预测查询能否回答问题，再用参考查询质疑获认可的答案。结果相同时直接进入质疑环节。它给出二元评分，还能标记疑似参考查询错误和问题歧义。

[![ROSE: An Intent-Centered Evaluation Metric for NL2SQL · 图 1](../../assets/papers/P37_fig1.png)](https://aclanthology.org/2026.acl-long.257.pdf#page=4)

> **读图**　图 1 的红线先独立判断预测查询，再用参考查询质疑判断。蓝线对应执行结果相同的情形，仍要经过质疑环节。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.257/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/CedricPei/ROSE) · 主主题 · [系统评测与可观测性](#evaluation) · [查询与结果验证](#verification)

---

<a id="item-p61"></a>

**[Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL](../papers.md#p61)**

**arXiv 2026** · Paper

检索漏表时，模型仍可能写出未展示的表名或使用未提供的标识符，得到与参考查询一致的结果。GEX 在执行匹配的基础上检查表名来源、标识符重映射后的结果和自然键常量的依据。作者固定检索到的表，在改名和重映射后的数据库副本上重新生成查询，比较哪种分数更能预测迁移表现。

[![Credit Without Context: Rethinking Execution Accuracy in Retrieval-Augmented Text-to-SQL · 图 1](../../assets/papers/P61_fig1.png)](https://arxiv.org/pdf/2612.11688#page=7)

> **读图**　图 1 固定一次检索结果，再分别在原库和重映射副本上生成查询。两次表现的差异有助于判断模型是否依赖记住的标识符。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.11688) · 主主题 · [系统评测与可观测性](#evaluation) · [查询与结果验证](#verification)

---

<a id="item-p63"></a>

**[What Does Tool Ablation Measure? A Text-to-SQL Agent Study](../papers.md#p63)**

**arXiv 2026** · Paper

工具消融可能同时移除工具的执行能力和它提供的信息渠道，因而无法区分二者的贡献。作者以语义层 SQL 翻译器为例，引入只返回物理字段映射、不执行翻译的只读替代工具，并与保留或移除翻译器的条件对比。实验表明，执行功能与信息获取的贡献可能方向相反，直接消融可能掩盖这一差异。

[![What Does Tool Ablation Measure? A Text-to-SQL Agent Study · 图 2](../../assets/papers/P63_fig2.png)](https://arxiv.org/pdf/2611.41327#page=7)

> **读图**　图 2 加入只返回映射的对照组。将它分别与完整工具和移除工具的情形比较，可以分辨字段信息与翻译功能各自的作用。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.41327) · 主主题 · [系统评测与可观测性](#evaluation)

---

<a id="item-p90"></a>

**[Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards](../papers.md#p90)**

**PVLDB 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p90) · Paper

作者请 SQL 专家复核 BIRD Mini-Dev 和 Spider 2.0-Snow 的问题、数据库与参考查询，并在 BIRD 开发集的一个子集上修订标注。对同一批智能体重新评分后，部分系统的相对排名发生变化。论文还提出 SAR-Agent，让智能体执行核验查询、生成诊断报告，再由人工判断和修订有争议的样例。

[![Pervasive Annotation Errors Break Text-to-SQL Benchmarks and Leaderboards · 图 4](../../assets/papers/P90_fig4.png)](https://www.vldb.org/pvldb/vol19/p931-jin.pdf#page=4)

> **读图**　图 4　SAR-Agent 以查询结果支持诊断。专家复查争议样例，标注员修订后重新提交检查，直到得到确认。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3796195.3796206) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/uiuc-kang-lab/text_to_sql_benchmarks) · 主主题 · [系统评测与可观测性](#evaluation) · [查询与结果验证](#verification)

---

<a id="item-p110"></a>

**[DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle](../papers.md#p110)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p110) · Paper

DAComp 将企业数据工作拆成四类独立任务。智能体根据需求编写设计说明，按规格建立或修改相互依赖的 SQL 文件，或从业务数据出发撰写分析报告。实现与变更任务在 DuckDB 中运行并对照参考结果，设计与分析任务按分层评分细则评阅。

[![DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle · 图 1](../../assets/papers/P110_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/aad9770292214981177c694368fae6e2-Paper-Conference.pdf#page=2)

> **读图**　图 1　以识别长期停滞的销售机会为例，图中依次给出设计文档、SQL 依赖图、需求变更和分析报告四种交付物。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aad9770292214981177c694368fae6e2-Abstract-Conference.html) · 主主题 · [系统评测与可观测性](#evaluation)

---

<a id="item-p128"></a>

**[Dr.Spider: A Diagnostic Evaluation Benchmark towards Text-to-SQL Robustness](../papers.md#p128)**

**ICLR 2023** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p128) · Paper

Dr.Spider 从 Spider 开发集构造约 1.5 万对样例，覆盖数据库、自然语言问题和 SQL 三类变化。改列名或换种问法时，模型需要保持原有查询含义，而改变排序方向或返回数量时，问题和参考 SQL 同步修改，模型也应相应调整查询。研究者逐类比较改动前后的执行准确率，并统计原本答对的样例中还有多少能继续答对。

[![Dr.Spider: A Diagnostic Evaluation Benchmark towards Text-to-SQL Robustness · 图 1](../../assets/papers/P128_fig1.png)](https://arxiv.org/pdf/2301.08881#page=2)

> **读图**　图 1　PICARD 原先能查出最年轻的三名获胜者及排名。改列名后模型遗漏限制，改问法后选错字段，要求返回八人时则把人数误解为年龄。

[![](../../assets/icons/file.svg) 论文原文](https://openreview.net/forum?id=Wc5bmZZU9cy) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/awslabs/diagnostic-robustness-text-to-sql) · 主主题 · [系统评测与可观测性](#evaluation)

---

<a id="item-i09"></a>

**[Cortex Analyst evaluations](../reports.md#i09)**

报告 · Snowflake

Snowflake 用语义视图中的已验证查询评测 Cortex Analyst。为避免直接命中参考答案，系统从临时视图中移除入选的问句与 SQL，保留其余示例引导生成。评判模型对照生成查询与参考查询的执行结果打分。修改语义视图后，团队可在同一题集上复测，逐条检查哪些原先答对的问题改后答错了。

[![](../../assets/icons/file.svg) 报告原文](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations) · 主主题 · [系统评测与可观测性](#evaluation) · [查询与结果验证](#verification)

---

<a id="item-i16"></a>

**[The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents](../reports.md#i16)**

报告 · ClickHouse

ClickHouse 从内部分析助手的日志中筛出 201 道业务题，把脱敏后的实体植入保留原表关系的合成数仓，让 29 个模型自行找表、多轮查询。三种模型独立求解，以多数一致的结果为参考。评审团结合结果集比对和文字答案判分，团队再按轮次、耗时和估算费用比较模型，并检查模型是否查到目标表、分析计划是否出错。

[![The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents · 核心图](../../assets/reports/I16.png)](https://clickhouse.com/uploads/jury_scoring_136c3e4d58.png)

[![](../../assets/icons/file.svg) 报告原文](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist) · 主主题 · [系统评测与可观测性](#evaluation) · [成本与执行效率](#efficiency)

---

<a id="item-i18"></a>

**[New AI agent observability and governance across BigQuery and Looker](../reports.md#i18)**

报告 · Google Cloud

Google Cloud 将智能体运行监测与对话审计分开。内置智能体的脱敏追踪不含提示词和生成的 SQL，按智能体启用的会话日志遇到受行列策略保护的数据源时会跳过该轮。团队可在 BigQuery 和 Looker 查看延迟与用量，按预估扫描量拦截超限查询，并将 Prism 上线前评测结果与生产日志对照。

[![New AI agent observability and governance across BigQuery and Looker · 核心图](../../assets/reports/I18.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/1_-_Unified_Agent_Observability_Framework_.max-1600x1600.png)

[![](../../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker) · 主主题 · [系统评测与可观测性](#evaluation) · [成本与执行效率](#efficiency) · [安全、隐私与数据治理](#governance)

---

<a id="item-i19"></a>

**[Frontier and Center: Why your data agents need a “wind tunnel”](../reports.md#i19)**

报告 · Google Cloud

Google Cloud 用内部模拟器测试数据智能体能否识别相互矛盾的指标口径。语言模型先把业务规则和员工误解写入蓝图，模拟器再按固定种子重放业务事件，生成数据表并记录注入的重复行等异常。出题程序据此计算参考答案，另跑易错 SQL，确认误用口径或漏掉去重会改变结果。智能体只能通过只读工具查表和检索文档。

[![Frontier and Center: Why your data agents need a “wind tunnel” · 核心图](../../assets/reports/I19.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/2_pMgxVcc.max-900x900.png)

[![](../../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents) · 主主题 · [系统评测与可观测性](#evaluation) · [查询与结果验证](#verification) · [置信度估计与不确定性处理](#uncertainty)

---

<a id="item-o32"></a>

**[Data Agent MNIST](../projects.md#o32)**

项目

Data Agent MNIST 让团队用自己的数仓快照和业务问题比较查询智能体。三个标注模型分别多轮查库，至少两个模型的结果集匹配时，系统才从中选取参考回答。评分时先对齐列名和数据行，再把数值比对结果交给不同厂商的模型，结合文字回答投票。项目附两个示例数仓，实际评测所需的问题和快照由使用者提供。

[![Data Agent MNIST · 核心图](../../assets/projects/O32.png)](https://raw.githubusercontent.com/ClickHouse/data-agent-mnist/a3c85e82ba47543a557c331e735336cdf6e9a5a9/docs/judge-panel.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/ClickHouse/data-agent-mnist) · 主主题 · [系统评测与可观测性](#evaluation) · [查询与结果验证](#verification)

---

<a id="item-p02"></a>

**[Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task](../papers.md#p02)**

**EMNLP 2018** · Paper

Spider 用来检验模型能否在训练时未见过的数据库上生成复杂 SQL。作者围绕 200 个多表数据库人工编写并复核问题与查询，覆盖多表连接、分组和嵌套查询。将同一数据库的所有问题分到同一集合后，论文测试的六种模型的整条 SQL 精确匹配率都低于按样例随机划分时的结果。

[![Spider: A Large-Scale Human-Labeled Dataset for Complex and Cross-Domain Semantic Parsing and Text-to-SQL Task · 图 2](../../assets/papers/P02_fig2.png)](https://aclanthology.org/D18-1425.pdf#page=3)

> **读图**　图 2 把 SQL 复核与问句改写分开。前者检查查询逻辑，后者检查自然语言是否准确表达了查询意图。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/D18-1425/) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p11"></a>

**[InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks](../papers.md#p11)**

**ICML 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p11) · Paper

InfiAgent-DABench 评测智能体能否根据用户问题分析 CSV 文件并给出正确结果。作者构建了带参考答案和输出格式要求的分析题，让智能体规划步骤、编写并执行 Python，再核对最终答案。论文还比较了不同模型，并用同一框架评测专门训练的数据分析智能体。

[![InfiAgent-DABench: Evaluating Agents on Data Analysis Tasks · 图 1](../../assets/papers/P11_fig1.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hu24s/hu24s.pdf#page=2)

> **读图**　图 1 的沙箱执行代码并把输出交还智能体。评分环节检查智能体据此提交的答案，代码成功运行只完成了中间一步。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v235/hu24s.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/InfiAgent/InfiAgent) · 关联 · [系统评测与可观测性](#evaluation) · [错误诊断与修复](#debugging)

---

<a id="item-p14"></a>

**[BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions](../papers.md#p14)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p14) · Paper

BIRD-INTERACT 评测系统能否通过对话澄清含糊的数据库请求，并在执行失败后修正操作。环境由数据库、知识库和用户模拟器组成，涵盖查询以及会改变数据库状态的增删改任务。作者分别测试按指定协议交互和在预算内自主选择动作两种设置。

[![BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions · 图 3](../../assets/papers/P14_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/496b549556509bbb9770bf9d335c5800-Paper-Conference.pdf#page=6)

> **读图**　图 3 中两种模式共享数据库和用户模拟器。区别在于由协议规定交互阶段，还是由智能体在预算内选择动作。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p47"></a>

**[A Survey on Employing Large Language Models for Text-to-SQL Tasks](../papers.md#p47)**

**ACM Computing Surveys 2025** · Paper

这篇综述沿提示工程和微调两条路线梳理大语言模型如何把问题转成 SQL。前者按输入准备、推理生成和结果处理拆解，后者按训练目标、训练方法、数据来源和模型评估组织。作者对照 Spider 1.0、BIRD 和 Spider 2.0 榜单，讨论表与列的匹配、候选纠错和执行反馈在不同任务中的作用。

[![A Survey on Employing Large Language Models for Text-to-SQL Tasks · 图 1](../../assets/papers/P47_fig1.png)](https://arxiv.org/pdf/2407.15186#page=3)

> **读图**　图 1 左侧关注推理时怎样组合问题、库表和示例，右侧关注怎样准备训练数据并评估微调后的模型。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1145/3737873) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p58"></a>

**[From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents](../papers.md#p58)**

**arXiv 2026** · Paper

FDABench2 将共享数据和业务知识的分析问题排成任务序列，考察智能体能否复用操作步骤、把学到的知识用于新问题，以及在数据或规则改变后区分新旧口径。作者根据匿名企业反馈组织公开数据，用参考程序和专家复核任务。评测让智能体带着不同的历史经验回答同一问题，比较正确率、工具调用量和成本。

[![From Solving Data Tasks to Learning a Data Space: Benchmarking Learning Capabilities of Data Agents · 图 2](../../assets/papers/P58_fig2.png)](https://arxiv.org/pdf/2612.16865#page=4)

> **读图**　图 2 上半部说明关联任务如何构造和验证，下半部对照答案与操作轨迹。可分别检查正确率是否提升、工具调用是否减少。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.16865) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/fdabench/FDABench2) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p64"></a>

**[Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL](../papers.md#p64)**

**arXiv 2026** · Paper

把问题拆成子问题再组合 SQL，能否提高查询准确率？作者固定数据库、表结构上下文和最终验证流程，比较直接生成、选择性分解和默认分解。试验中，分解解决了部分直接生成失败的问题，也引入了新错误，整体准确率未显著提高，推理耗时增加。

[![Rethinking Decomposition: A Controlled Pilot Study of Agentic Text-to-SQL · 图 1](../../assets/papers/P64_fig1.png)](https://arxiv.org/pdf/2611.38183#page=3)

> **读图**　图 1 的两条路径从相同上下文出发，在验证前重新汇合。这样可把中间是否拆分问题作为比较重点。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2611.38183) · 关联 · [系统评测与可观测性](#evaluation) · [成本与执行效率](#efficiency)

---

<a id="item-p78"></a>

**[UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data](../papers.md#p78)**

**ACL 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p78) · Paper

UniDataBench 从行业报告提取分析结论，合成保留相应趋势的跨来源数据，评测智能体能否重新发现这些趋势并写出分析摘要。配套的 ReActInsight 根据字段名称、类型和样例值寻找数据间的连接关系，把业务目标拆成子问题。它在沙箱中执行和修正 SQL 或 Python 代码，再依据图表和计算结果汇总发现。

[![UniDataBench: Evaluating Data Analytics Agents Across Structured and Unstructured Data · 图 3](../../assets/papers/P78_fig3.png)](https://aclanthology.org/2026.acl-long.1556.pdf#page=6)

> **读图**　图 3 用销售下滑展示分析顺序。先定位跨来源关联，再分解问题、执行代码，最后把计算结果和图表写入结论。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.acl-long.1556/) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p79"></a>

**[DataSpace: Benchmarking Data Agents for Verifiable Analytics over Heterogeneous Workspaces](../papers.md#p79)**

**arXiv 2026** · Paper

DataSpace 要求智能体在同一工作区的数据库、文件、文档和视频中定位分析所需的信息，提交包含全部结果的 CSV 表。作者从可执行的 Text-to-SQL 任务出发，转换语言、抽样关联记录并将证据分布到不同载体，经专家复核后固定答案。评测器按任务指定的类型、精度和行序规则核对整张表。

[![DataSpace: Benchmarking Data Agents for Verifiable Analytics over Heterogeneous Workspaces · 图 2](../../assets/papers/P79_fig2.png)](https://arxiv.org/pdf/2608.03451#page=4)

> **读图**　图 2 从已有 SQL 任务生成多种载体中的证据。复核后同时得到智能体可见的工作区，以及评分器使用的答案表和判分配置。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2608.03451) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/DataSpace) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p80"></a>

**[Argo-Bench: Evaluating Data Agents on Enterprise-Scale Workflows](../papers.md#p80)**

**arXiv 2026** · Paper

Argo-Bench 模拟纽约外卖平台，把订单、结算等业务记录写入企业数据仓库，将模拟器中的欺诈标签和后续经营结果留给评分器使用。智能体只能通过给定时点前的仓库数据还原业务事实，借助 SQL 和 Python 提交预测、预算分配等决策。评分器根据隐藏状态和模拟后果打分，每项任务另有可执行的参考解。

[![Argo-Bench: Evaluating Data Agents on Enterprise-Scale Workflows · 图 1](../../assets/papers/P80_fig1.png)](https://arxiv.org/pdf/2610.02122#page=2)

> **读图**　图 1 下半部以预测为例。智能体只能访问截至四月底的数据，评分器可用五月的实际结果衡量预测质量。

[![](../../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2610.02122) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/TextQLLabs/Argo-Bench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p85"></a>

**[DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models](../papers.md#p85)**

**EMNLP 2024** · Paper

DA-Code 把真实项目中的数据整理、探索性分析和机器学习任务放入可执行的工作环境。基线智能体 DA-Agent 读取任务与本地文件，通过 Bash、Python 和 SQL 检查数据、运行代码并依据反馈修正，最后提交结果文件或文本。评测脚本按输出类型核对表格和图表，或对机器学习指标做归一化评分。

[![DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models · 图 2](../../assets/papers/P85_fig2.png)](https://aclanthology.org/2024.emnlp-main.748.pdf#page=3)

> **读图**　图 2 中，任务设计者同时准备数据、执行环境和评分脚本。另一位标注者再核对难度与评分规则，检查任务能否复现。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2024.emnlp-main.748/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/yiyihum/da-code) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p86"></a>

**[DSAgentBench: Can Agents Automate End-to-End Data-Science Workflows in Real Computer Environments?](../papers.md#p86)**

**EMNLP 2026** · Paper

DSAgentBench 让智能体在 Ubuntu 桌面上操作编辑器、笔记本、浏览器和终端，完成取数、特征工程、建模或可视化等任务。智能体根据屏幕截图和可选的无障碍树读取中间状态，决定下一步操作。逐题编写的脚本检查最终产物、分析结果和模型表现，允许智能体自行选择完成路径。

[![DSAgentBench: Can Agents Automate End-to-End Data-Science Workflows in Real Computer Environments? · 图 4](../../assets/papers/P86_fig4.png)](https://aclanthology.org/2026.emnlp-main.107.pdf#page=6)

> **读图**　图 4 从任务配置初始化虚拟机。智能体通过界面操作软件，最后由脚本检查产物，因此不同操作路径可以得到相同评分。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-main.107/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/vis-nlp/DSAgentBench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p91"></a>

**[Are Large Language Models Ready for Multi-Turn Tabular Data Analysis?](../papers.md#p91)**

**ICML 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p91) · Paper

CoTA 用多智能体模拟业务人员和分析人员围绕表格展开的连续对话，再标注每轮应完成的操作与答案。评测区分常规分析、执行操作、使用私有库及两者结合的场景，分别检查代码题和选择题。作者比较了直接作答、调用工具和利用对话反思的分析方式，考察模型如何将先前信息用于后续问题。

[![Are Large Language Models Ready for Multi-Turn Tabular Data Analysis? · 图 2](../../assets/papers/P91_fig2.png)](https://raw.githubusercontent.com/mlresearch/v267/main/assets/li25aj/li25aj.pdf#page=4)

> **读图**　图 2　从表格资源出发，模拟环境为不同角色设置目标和场景，记录多轮交互，再从日志中整理出可评分的问题与答案。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v267/li25aj.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/tapilot-crossing/tapilot_code) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p99"></a>

**[SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation](../papers.md#p99)**

**NeurIPS Datasets and Benchmarks 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p99) · Paper

SpreadsheetBench 从 Excel 论坛整理了 912 条操作指令，保留多表布局、格式等实际文件特征。作者为适合变换数据的题目构造多份测试文件，执行同一段代码并核对指定区域。评测既记录通过部分用例的得分，也统计所有用例都通过的指令比例。

[![SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation · 图 2](../../assets/papers/P99_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2024/file/ac840df270ac537dd74530a15c332684-Paper-Datasets_and_Benchmarks_Track.pdf#page=4)

> **读图**　图 2　从论坛问题和原始附件出发，标注者整理输入、目标区域和参考答案，再改变数据，逐份执行并核对同一个解法。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ac840df270ac537dd74530a15c332684-Abstract-Datasets_and_Benchmarks_Track.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/SpreadsheetBench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p103"></a>

**[DSBench: How Far Are Data Science Agents from Becoming Data Science Experts?](../papers.md#p103)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p103) · Paper

DSBench 收录 466 道数据分析题和 74 项数据建模任务。分析题要求结合题面、图片和电子表格找到答案，建模任务要求从竞赛文件训练模型并提交预测。作者分别按答案正确率和相对于基线及竞赛最佳成绩的表现评价两类任务，保留了跨文件推理和长上下文要求。

[![DSBench: How Far Are Data Science Agents from Becoming Data Science Experts? · 图 1](../../assets/papers/P103_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/50e9ad960ae78b741a6b4fea533f2eaf-Paper-Conference.pdf#page=2)

> **读图**　图 1　以选民人数统计为例，智能体要从题面表格查出选区编号，再用代码筛选另一份工作簿中的记录，将计数结果与答案比对。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/50e9ad960ae78b741a6b4fea533f2eaf-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/LiqiangJing/DSBench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p109"></a>

**[InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation](../papers.md#p109)**

**ICLR 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p109) · Paper

InsightBench 按 ServiceNow 表结构合成业务数据，预先设置诸如工单处理时间逐渐变长的现象。智能体拿到一个分析目标后，自行提出问题、编写代码、绘图并解释结果。评测将逐条发现和最终摘要分别与专家笔记比较。

[![InsightBench: Evaluating Business Analytics Agents Through Multi-Step Insight Generation · 图 2](../../assets/papers/P109_fig2.png)](https://proceedings.iclr.cc/paper_files/paper/2025/file/0dfe31d6e703e138d46a7d2fced38b7c-Paper-Conference.pdf#page=4)

> **读图**　图 2　从工单表出发，研究者用斜率控制处理时长的变化，再记录每一步的问题、图表、解释以及是否发现了预设趋势。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ServiceNow/insight-bench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p120"></a>

**[KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes](../papers.md#p120)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p120) · Paper

KramaBench 从六个领域的 24 个数据源收集约 1,700 份文件，设计了 104 道需要跨文件查找、清洗、整合和分析的题目。研究者为每题独立复现解法，从参考流程中提取必要操作，再把这些操作改写成可单独作答的子题。评测分别检查最终答案、生成流程对必要操作的覆盖率，以及给定子题时的实现能力，并对比自行找文件与直接提供相关文件两种条件。

[![KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes · 图 3](../../assets/papers/P120_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7132f7446c0d61726c523a1af7a6a74-Paper-Conference.pdf#page=5)

> **读图**　图 3　完整任务的答案与参考答案比对，生成流程按必要操作的覆盖率评价。将这些操作拆成独立子题再测，可以检查系统能否实现指定步骤。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/Kramabench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p125"></a>

**[CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks?](../papers.md#p125)**

**ICML 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p125) · Paper

CoDA-Bench 根据 Kaggle 数据集在分析笔记中共同出现的频率，把主题相近的文件放进同一目录环境。研究者从可复现的计算结果反推问题，记录所需文件和参考答案，经模型试答和人工复核后保留 1,009 道题。智能体只收到分析目标，需要在 Linux 沙箱中探索目录并编程作答，评测分别核对所用文件集合和最终答案。

[![CoDA-Bench: Can Code Agents Handle Data-Intensive Tasks? · 图 1](../../assets/papers/P125_fig1.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26ar/zhang26ar.pdf#page=1)

> **读图**　图 1　上方对比代码任务与数据分析任务。下方示例要求先在混杂文件中找到相关表，再将 GDP 数值与国家名整合后计算答案。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/zhang26ar.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/CoDA-Bench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-p133"></a>

**[Next-Generation Database Interfaces: A Survey of LLM-Based Text-to-SQL](../papers.md#p133)**

**TKDE 2025** · Paper

这篇综述从问题歧义、表列关系、复杂 SQL 和跨领域迁移四个难点出发，梳理大模型如何把自然语言问题转换为数据库查询。作者将上下文学习拆成任务分解、提示优化、推理增强和执行反馈四类做法，再与预训练、数据增强和多任务微调等训练方法对照。论文还区分了比较 SQL 结构、核对执行结果和衡量执行效率的指标，说明不同基准各自检验哪些能力。

[![Next-Generation Database Interfaces: A Survey of LLM-Based Text-to-SQL · 图 3](../../assets/papers/P133_fig3.png)](https://arxiv.org/pdf/2406.08426#page=3)

> **读图**　图 3　分类树上方按数据集特征和评价方式整理基准，下方按上下文学习与微调拆分技术路线。每个分支列出代表工作，可沿同一方法的多个分支查看它组合了哪些技术。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/TKDE.2025.3609486) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-i15"></a>

**[Inside Vera, DoorDash’s Data Agent](../reports.md#i15)**

报告 · DoorDash · 2026-09-16

DoorDash 的数据源分散，同一指标在不同业务线可能有不同口径。Vera 并行检索业务人员编写的指标说明和已建模的表、字段与关联关系，将查询限制在已验证的数据源内。团队从日常讨论和工单中提炼评测题，由业务负责人审核，用这些题决定新知识何时可以启用，并检查系统是否选对表、答对问题。

[![Inside Vera, DoorDash’s Data Agent · 核心图](../../assets/reports/I15.png)](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)

[![](../../assets/icons/file.svg) 报告原文](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-i20"></a>

**[What’s new with Google Data Cloud](../reports.md#i20)**

报告 · Google Cloud

Google Cloud 按周汇总数据产品更新。围绕对话式分析，Knowledge Catalog 把不同平台的指标公式、关联路径和底表组织成上下文图，供智能体查询时复用。团队可将已发布的 BigQuery 智能体配置导出到 Git，用 Cloud Build 跨环境部署。汇总还介绍了用合成数据和参考答案测试智能体、按语义评估 SQL 的方法。

[![](../../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-i23"></a>

**[How to Build Your In-House Analytics Agent Fully with Open Source](../reports.md#i23)**

报告 · nao

nao 的自建分析智能体指南建议从一个高频业务问题和 5 至 10 张表起步，整理表结构、样本行、dbt 模型、关联规则和指标口径。团队把真实问题和参考 SQL 配成测试用例，每次改动上下文后重跑，比较各类问题的准确率、耗时和成本。若移除规则文件后表现更好，就清理或重写规则。上线后再把失败对话补入测试集。

[![](../../assets/icons/file.svg) 报告原文](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-i24"></a>

**[QueryGPT – Natural Language to SQL Using Generative AI](../reports.md#i24)**

报告 · Uber

随着 QueryGPT 收录的表和 SQL 示例增多，Uber 发现，直接用用户问题检索相似表结构和示例时，生成的 SQL 准确率下降。团队改为先按业务意图缩小检索范围，再让用户确认候选表，最后裁去宽表中的无关字段。评测时，团队还用人工核定的意图和表替换系统的选择，检查在输入正确的条件下，生成器仍会犯哪些错。

[![QueryGPT – Natural Language to SQL Using Generative AI · 核心图](../../assets/reports/I24.png)](https://tb-static.uber.com/prod/udam-assets/5ea07979-5144-470c-917e-21e634154bdd.png)

[![](../../assets/icons/file.svg) 报告原文](https://www.uber.com/us/en/blog/query-gpt/) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-o14"></a>

**[BIRD-INTERACT](../projects.md#o14)**

项目

BIRD-INTERACT 提供交互式 Text-to-SQL 评测环境。对话模式按固定顺序澄清需求、提交 SQL 和处理追问，智能体模式允许模型在预算内自行选择查文档、试跑 SQL 或询问模拟用户。ADK 版在首轮通过测试后重新执行提交的 SQL 并保存数据库快照，让后续任务能接着使用首轮创建的表或修改的数据。

[![BIRD-INTERACT · 核心图](../../assets/projects/O14.png)](https://raw.githubusercontent.com/bird-bench/BIRD-Interact/a0c1eedf9ed47e735687308311ea3d6cd2f32514/materials/workflow.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/bird-bench/BIRD-Interact) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-o20"></a>

**[nao](../projects.md#o20)**

项目

nao 让数据团队把数仓元数据、dbt 项目和业务规则整理成分析智能体可读的文件。用户在对话中提问，智能体可调用数仓查询，再用本地 DuckDB 联查已有结果与文件，并将分析做成可分享的交互式报表。团队修改上下文后，可用预设问题重跑测试，将实际结果与参考 SQL 的查询结果比对。

[![nao · 核心图](../../assets/projects/O20.png)](https://raw.githubusercontent.com/getnao/nao/212d8d477bb36e0785f961c9aea0debe3dadbb83/.github/images/nao_UI.png)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/getnao/nao) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-o30"></a>

**[DataAgentBench](../projects.md#o30)**

项目

DataAgentBench 用 12 个数据集的 54 道题评测跨库问答，要求智能体处理格式不一致的关联键、非结构化文本和领域规则。内置智能体可用只读查询取数，再用容器中的 Python 处理跨库结果。每题有独立校验器，可按题意接受并列答案。榜单先计算每题多次运行的通过率，在各数据集内取平均，再对数据集等权平均。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/ucbepic/DataAgentBench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-o31"></a>

**[DataSpace](../projects.md#o31)**

项目

DataSpace 评测智能体能否从同一任务的表格、数据库、文档和视频中找出证据，合并为完整的 CSV 结果表。评测器忽略列名和列序，按每题规定的类型、单位和精度尝试一一匹配各列，再核对整行及重复次数。只有整表匹配才算答对。410 道题均公开输入，其中 60 道提供参考表和判分配置，可在本地计分。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/HKUSTDial/DataSpace) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-b07"></a>

**[BIRD-INTERACT](../benchmarks.md#b07)**

评测 · [提出论文 · ICLR 2026](../papers.md#p14) [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p14)

BIRD-INTERACT 为智能体提供数据库文档、知识库和模拟用户。对话模式按规定阶段澄清需求和处理追问，智能体模式允许自主选择提问、查看文档或执行 SQL。评测通过测试用例检查查询结果和数据库操作。

[![](../../assets/icons/file.svg) 评测来源](https://bird-interact.github.io/) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-b08"></a>

**[Data Agent Benchmark (DAB)](../benchmarks.md#b08)**

评测 · [提出论文 · EMNLP 2026](../papers.md#p15)

智能体根据自然语言问题和库表说明，可反复只读查询多个数据库并运行 Python，对齐格式不一致的关联键，从文本中提取信息，按业务规则计算并提交答案。逐题脚本检查数值是否在容差内、集合元素是否齐全。Pass@1 先在各数据集内平均每题通过率，再对各数据集等权平均。仅覆盖答案确定的只读分析。

[![Data Agent Benchmark (DAB) · 核心图](../../assets/papers/P15_fig1.png)](https://aclanthology.org/2026.emnlp-main.1872.pdf#page=2)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/ucbepic/DataAgentBench) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-b19"></a>

**[DataSpace](../benchmarks.md#b19)**

评测 · [提出论文 · arXiv 2026](../papers.md#p79)

智能体收到自然语言问题和独立工作目录，可用 SQL、代码及文档和视频解析工具整合多源证据，提交完整的 CSV 结果表。评测器忽略列名和列序，按类型和精度规范化数值，逐行核对内容及重复次数，仅在题目要求排序时检查行序。整表匹配才算答对，未提交的题目计为错误。官方统计全部 410 题的正确率，公开答案仅供本地核验其中 60 题。

[![DataSpace · 核心图](../../assets/papers/P79_fig2.png)](https://arxiv.org/pdf/2608.03451#page=4)

[![](../../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/HKUSTDial/DataSpace) · 关联 · [系统评测与可观测性](#evaluation)

---

<a id="item-w16"></a>

**[Awesome Text2SQL](../resources.md#w16)**

学习资源

按综述、经典模型、基础模型和微调等栏目整理自然语言转 SQL 的研究资料。读者可查找 Spider 等数据集的论文、代码和下载入口，对照执行准确率与精确匹配率的定义，并从实践项目中找到微调工具。

[![](../../assets/icons/github.svg) 资源入口](https://github.com/eosphoros-ai/Awesome-Text2SQL) · 关联 · [系统评测与可观测性](#evaluation)

**同页相关资料**

- [Can LLM Already Serve as A Database Interface? A BIg Bench for Large-Scale Database Grounded Text-to-SQLs](#item-p08) · NeurIPS 2023 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p08)
- [GBV-SQL: Guided Generation and SQL2Text Back-Translation Validation for Multi-Agent Text2SQL](#item-p35) · ACL 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p35)
- [Text-to-SQL in the Era of Large Language Models: A Survey of Reasoning-Centric and Efficiency-Centric Approaches](#item-p48) · Electronics 2026
- [Holmes-SQL: Benchmarking LLM Agents on Evidence-Aware Investigative Reasoning over Structured Databases](#item-p49) · EMNLP 2026
- [FINCH 2.0: Knowing When Not to Answer in Conversational Financial Text-to-SQL](#item-p60) · arXiv 2026
- [Be CARE-ful with Text-to-SQL Benchmarks](#item-p69) · NeurIPS 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p69)
- [SWE-SQL: Illuminating LLM Pathways to Solve User SQL Issues in Real-World Applications](#item-p71) · NeurIPS 2025 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p71)
- [PARROT: A Benchmark for Evaluating LLMs in Cross-System SQL Translation](#item-p72) · arXiv 2025
- [ABISS: Evaluating Text-to-SQL Systems Through Agent Interaction](#item-p82) · arXiv 2026
- [SpotIt: Evaluating Text-to-SQL Evaluation with Formal Verification](#item-p111) · ICLR 2026 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p111)
- [Benchmarking Text-to-SQL under Role-Based Access Control](#item-p132) · PACMMOD 2026 · SIGMOD 2027 [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p132)
- [Inside OpenAI’s in-house data agent](#item-i11) · OpenAI
- [Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions](#item-i12) · Anthropic
- [Creating AI agent solutions for warehouse data access and security](#item-i25) · Meta
- [FINCH 2.0](#item-b14)
- [CAREFUL](#item-b15)

[↑ 返回主题导航](#top)
