<a id="top"></a>

# 数据准备 · Data Preparation

[返回目录](../../README.md) · 共 14 条 · 主主题 5 条 · 关联 9 条

> **如何将原始资料转换为可用数据？**
>
> 处理、清洗或集成数据。为一次查询选择字段归入数据理解。

[清洗、抽取、集成与转换 (14)](#transformation)

<a id="transformation"></a>

## 清洗、抽取、集成与转换 · Cleaning, Extraction, Integration & Transformation

如何从表格和文档中抽取信息、统一格式并整合数据？

<a id="item-p43"></a>

**[DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing](../papers.md#p43)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p43) · Paper

从长合同中一次提取多类条款容易遗漏内容。DocETL 接收用户用 YAML 描述的处理流程，智能体可按条款类型拆分抽取任务，或将长文分块、补入邻近上下文再汇总。系统为任务生成检查标准，在样本文档上比较候选方案，选出用于处理整批文档的流程。

[![DocETL: Agentic Query Rewriting and Evaluation for Complex Document Processing · 图 1](../../assets/papers/P43_fig1.png)](https://arxiv.org/pdf/2410.12189#page=2)

> **读图**　图 1 以按人汇总违规记录为例。优化器可以拆开抽取任务，也可以分块处理文档，随后继续评估新生成的操作。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3746405.3746426) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ucbepic/docetl) · 主主题 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-p44"></a>

**[AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework](../papers.md#p44)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p44) · Paper

用户问哪个国家二月获得的奖牌最多，表里却只在选手姓名旁标出国家代码，日期和奖牌数也可能格式不一。AutoPrep 先把问题写成类似 SQL 的分析草稿，逐个子句确定要派生、规范化或保留哪些列。不同智能体分工编写和执行 Python 代码，依据报错修正程序，再把处理后的表交给问答模型。

[![AutoPrep: Natural Language Question-Aware Data Preparation with a Multi-Agent Framework · 图 4](../../assets/papers/P44_fig4.png)](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf#page=6)

> **读图**　图 4 的奖牌统计需要按国家和月份分组。流程先从姓名旁提取国家代码，并统一日期和计数格式，再把表交给分析器。

[![](../../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/AutoPrep) · 主主题 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-p99"></a>

**[SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation](../papers.md#p99)**

**NeurIPS Datasets and Benchmarks 2024** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p99) · Paper

SpreadsheetBench 从 Excel 论坛整理了 912 条操作指令，保留多表布局、格式等实际文件特征。作者为适合变换数据的题目构造多份测试文件，执行同一段代码并核对指定区域。评测既记录通过部分用例的得分，也统计所有用例都通过的指令比例。

[![SpreadsheetBench: Towards Challenging Real World Spreadsheet Manipulation · 图 2](../../assets/papers/P99_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2024/file/ac840df270ac537dd74530a15c332684-Paper-Datasets_and_Benchmarks_Track.pdf#page=4)

> **读图**　图 2　从论坛问题和原始附件出发，标注者整理输入、目标区域和参考答案，再改变数据，逐份执行并核对同一个解法。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ac840df270ac537dd74530a15c332684-Abstract-Datasets_and_Benchmarks_Track.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/RUCKBReasoning/SpreadsheetBench) · 主主题 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-p104"></a>

**[Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation](../papers.md#p104)**

**PVLDB 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p104) · Paper

MegaTran 处理用户只给出少量输入输出示例、转换规则不完整的场景。轻量模型先识别转换类型，补充任务说明，再由更大的模型生成代码。执行器用示例检查代码，出错时反馈修复建议，必要时检索相关库的文档。论文比较了不同数据转换任务的正确率和模型调用成本。

[![Weak-to-Strong Prompts with Lightweight-to-Powerful LLMs for High-Accuracy, Low-Cost, and Explainable Data Transformation · 图 4](../../assets/papers/P104_fig4.png)](https://www.vldb.org/pvldb/vol18/p2371-tang.pdf#page=5)

> **读图**　图 4　图中展开了代码生成阶段。生成的程序先接受测试，未通过时可根据错误反馈修改代码，或把相关文档补入提示后重试。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3742728.3742734) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/HKUSTDial/megatran) · 主主题 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-o13"></a>

**[DocETL](../projects.md#o13)**

项目

DocETL 让用户用提示词和输出字段定义文档处理流程。例如，map 调用模型逐条为工单标注类别和优先级，reduce 按类别分组，再让模型根据组内原文生成摘要。用户还可调用 MOAR 优化器，按自定义指标和调用成本比较改换模型、重写提示词或拆分算子的方案，再执行选定的流程。

[![DocETL · 核心图](../../assets/projects/O13.png)](https://raw.githubusercontent.com/ucbepic/docetl/e2aa4caccef6753fc06e4db9eaa923c0ad4b77e1/docs/assets/docetl-overview.svg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/ucbepic/docetl) · 主主题 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-p51"></a>

**[DataLab: A Unified Platform for LLM-Powered Business Intelligence](../papers.md#p51)**

**ICDE 2025** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p51) · Paper

DataLab 把数据准备、查询、分析和制图放在同一本可编辑的计算笔记本中。平台从历史脚本和数据血缘中提取业务知识，结合企业术语构建知识图谱，供各任务智能体查阅。智能体通过共享缓冲区交换中间结果，按单元格依赖选择上下文，用户可以修改生成的 SQL、Python 代码或图表后继续分析。

[![DataLab: A Unified Platform for LLM-Powered Business Intelligence · 图 1](../../assets/papers/P51_fig1.png)](https://arxiv.org/pdf/2412.02205#page=3)

> **读图**　图 1 上层展示不同智能体操作的笔记本，下层说明领域知识、通信和单元格依赖怎样决定它们能读取哪些上下文。

[![](../../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65448.2025.00326) · 关联 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-p85"></a>

**[DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models](../papers.md#p85)**

**EMNLP 2024** · Paper

DA-Code 把真实项目中的数据整理、探索性分析和机器学习任务放入可执行的工作环境。基线智能体 DA-Agent 读取任务与本地文件，通过 Bash、Python 和 SQL 检查数据、运行代码并依据反馈修正，最后提交结果文件或文本。评测脚本按输出类型核对表格和图表，或对机器学习指标做归一化评分。

[![DA-Code: Agent Data Science Code Generation Benchmark for Large Language Models · 图 2](../../assets/papers/P85_fig2.png)](https://aclanthology.org/2024.emnlp-main.748.pdf#page=3)

> **读图**　图 2 中，任务设计者同时准备数据、执行环境和评分脚本。另一位标注者再核对难度与评分规则，检查任务能否复现。

[![](../../assets/icons/file.svg) 论文原文](https://aclanthology.org/2024.emnlp-main.748/) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/yiyihum/da-code) · 关联 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-p110"></a>

**[DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle](../papers.md#p110)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p110) · Paper

DAComp 将企业数据工作拆成四类独立任务。智能体根据需求编写设计说明，按规格建立或修改相互依赖的 SQL 文件，或从业务数据出发撰写分析报告。实现与变更任务在 DuckDB 中运行并对照参考结果，设计与分析任务按分层评分细则评阅。

[![DAComp: Benchmarking Data Agents across the Full Data Intelligence Lifecycle · 图 1](../../assets/papers/P110_fig1.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/aad9770292214981177c694368fae6e2-Paper-Conference.pdf#page=2)

> **读图**　图 1　以识别长期停滞的销售机会为例，图中依次给出设计文档、SQL 依赖图、需求变更和分析报告四种交付物。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aad9770292214981177c694368fae6e2-Abstract-Conference.html) · 关联 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-p120"></a>

**[KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes](../papers.md#p120)**

**ICLR 2026** [<img src="../../assets/icons/ccf-a.svg" width="48" height="18" align="absmiddle" alt="CCF A">](../ccf-a.md#p120) · Paper

KramaBench 从六个领域的 24 个数据源收集约 1,700 份文件，设计了 104 道需要跨文件查找、清洗、整合和分析的题目。研究者为每题独立复现解法，从参考流程中提取必要操作，再把这些操作改写成可单独作答的子题。评测分别检查最终答案、生成流程对必要操作的覆盖率，以及给定子题时的实现能力，并对比自行找文件与直接提供相关文件两种条件。

[![KramaBench: A Benchmark for AI Systems on Data-to-Insight Pipelines over Data Lakes · 图 3](../../assets/papers/P120_fig3.png)](https://proceedings.iclr.cc/paper_files/paper/2026/file/e7132f7446c0d61726c523a1af7a6a74-Paper-Conference.pdf#page=5)

> **读图**　图 3　完整任务的答案与参考答案比对，生成流程按必要操作的覆盖率评价。将这些操作拆成独立子题再测，可以检查系统能否实现指定步骤。

[![](../../assets/icons/file.svg) 论文原文](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html) · [![](../../assets/icons/github.svg) 官方代码](https://github.com/mitdbg/Kramabench) · 关联 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-i17"></a>

**[Agentic data science with the Data Agent Kit](../reports.md#i17)**

报告 · Google Cloud

文章以支付欺诈复核为例，展示如何用 Data Agent Kit 将手动分析改为每日任务。智能体生成 PySpark 笔记本和 dbt 项目，开发者审核去重与关联逻辑，用有标签的交易训练随机森林。工具将 YAML 定义转成 Airflow DAG，每日导入、清洗数据并复用模型评分，将欺诈概率达到 50% 的无标签交易写入 Spanner 供人工复核。

[![Agentic data science with the Data Agent Kit · 核心图](../../assets/reports/I17.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/5_spanner_results.max-1800x1800.png)

[![](../../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit) · 关联 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-o22"></a>

**[DeepAnalyze](../projects.md#o22)**

项目

DeepAnalyze 用 8B 模型根据研究目标和文件清单安排数据准备、建模与可视化。命令行示例中，模型分轮生成 Python 代码，程序在数据目录中执行，把输出或带出错行的异常信息作为下一轮输入。模型据此决定继续探查、修正代码或撰写报告，可将多个 CSV 和 Excel 文件纳入同一次分析。

[![DeepAnalyze · 核心图](../../assets/projects/O22.jpg)](https://raw.githubusercontent.com/ruc-datalab/DeepAnalyze/afc697a11675c59683b9f6596c3ab3b3d661182a/assets/deepanalyze.jpg)

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/ruc-datalab/DeepAnalyze) · 关联 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-o33"></a>

**[Data Agent Kit](../projects.md#o33)**

项目

Data Agent Kit 为编程智能体提供 Google 数据云技能和 MCP 工具，可按自然语言要求生成 dbt 转换、BigQuery SQL 和建模笔记本。对需要反复查看查询结果的分析，技能要求智能体在能执行单元时逐步核对输出，再决定下一步。独立文件模式下，插件先写完整笔记本，等用户运行并保存后再读取结果、定位错误。

[![](../../assets/icons/github.svg) 项目仓库](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) · 关联 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-b24"></a>

**[DA-Code](../benchmarks.md#b24)**

评测 · [提出论文 · EMNLP 2024](../papers.md#p85)

共 500 道数据整理、探索性分析和机器学习题。智能体按题意在 Docker 沙箱中用 Bash、Python 和 SQL 探查文件与数据库，根据执行反馈修改代码。表格须在指定列上与参考结果一致，图表须匹配数据和指定绘图属性。机器学习结果按各题指标相对基线和最佳成绩归一化到 0～1。仓库仅附 100 个样例，全量数据需另取。

[![DA-Code · 核心图](../../assets/papers/P85_fig2.png)](https://aclanthology.org/2024.emnlp-main.748.pdf#page=3)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/yiyihum/da-code) · 关联 · [清洗、抽取、集成与转换](#transformation)

---

<a id="item-b26"></a>

**[DSAgentBench](../benchmarks.md#b26)**

评测 · [提出论文 · EMNLP 2026](../papers.md#p86)

智能体接收自然语言任务，依据截图或无障碍树操作 Ubuntu 桌面，在 VS Code 或 Jupyter 中清洗数据、查询数据库或建模，按要求保存脚本、图表或模型。评测器按题检查文件、数值误差或模型性能，分项给分。部分图表和报告通过规则检查后，再由模型评审。每题满分 1 分，论文将得分达到 0.95 的任务计为成功。

[![DSAgentBench · 核心图](../../assets/papers/P86_fig4.png)](https://aclanthology.org/2026.emnlp-main.107.pdf#page=6)

[![](../../assets/icons/github.svg) 评测来源](https://github.com/vis-nlp/DSAgentBench) · 关联 · [清洗、抽取、集成与转换](#transformation)

[↑ 返回主题导航](#top)
