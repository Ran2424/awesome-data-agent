<a id="top"></a>

# 系统与工业实践 · Systems & Industry Case Studies

[首页](../README.md) · 48 个系统与案例 · 56 条资料

**案例选读**　[Uber 如何确认候选表](#sys-i24) · [WrenAI 如何将指标转成 SQL](#sys-o02) · [DoorDash 如何核验指标口径](#sys-i15)

<details>
<summary>按名称查找系统与案例（A–Z）</summary>

| 系统与案例 | 类型 | 一句话简介 |
| --- | --- | --- |
| [ADEPT-SQL](#sys-p21) | 论文 | 结合专业术语扩展、表列匹配和历史查询检索，为企业数据库中的小型开源模型提供 SQL 生成上下文。 |
| [Analytic Agent](#sys-p52) | 论文 | 通过已有分析 API 查询指标，沿用企业的访问权限。 |
| [BigQuery](#sys-i03) | 报告 | 通过预连接视图、术语表和已验证查询统一业务口径。 |
| [BigQuery / Looker](#sys-i18) | 报告 | 分开监测运行性能和审计对话，按预计扫描量限制查询。 |
| [ByteDance](#sys-p59) | 论文 | 以证据、计划、结果三类契约约束大数据诊断与分析，并用 Pacta 领域语言和确定性编译器生成受业务语义约束的 SQL。 |
| [Claude Tag](#sys-i12) | 报告 | 在 Slack 中复用团队分析方法，结合故障记录解释指标波动。 |
| [Cube](#sys-o12) | 项目 | 让 BI 工具与智能体共享指标、关联关系和权限规则。 |
| [D-Bot](#sys-p57) | 论文 | 从数据库诊断文档提取知识，检索相关工具，并通过树搜索和智能体协作定位告警根因、生成处理建议。 |
| [Data Agent Kit](#sys-i17) | 报告 | 将支付欺诈分析从一次性笔记本转成每日运行的复核流程。 |
| [Data Agent Kit](#sys-o33) | 项目 | 生成 dbt 转换、BigQuery 查询和可逐步检查的建模笔记本。 |
| [Data Agent MNIST](#sys-i16) | 报告 | 在合成数仓中比较查询质量、交互轮数、延迟和费用。 |
| [Data Agent MNIST](#sys-o32) | 项目 | 在自有数仓快照上比较智能体回答，用多个模型交叉评分。 |
| [Data Formulator](#sys-o34) | 项目 | 在同一分析步骤上尝试不同的数据转换，并排比较图表。 |
| [Databricks Genie](#sys-i02) | 报告 | 用同义词、指标表达式和回归用例减少选列与计算错误。 |
| [DataFoundry](#sys-o18) | 项目 | 从检查点分支，针对结果表中的选定行列继续追问。 |
| [Dataherald](#sys-o04) | 项目 | 按问题检索表描述和示例查询，在试运行后修订 SQL。 |
| [DataHub Analytics Agent](#sys-i22) | 报告 | 在写 SQL 前检索术语、表负责人和数据新鲜度。 |
| [DataHub Analytics Agent](#sys-o21) | 项目 | 把对话中确认的指标修订建议写回数据目录。 |
| [DataLab](#sys-p51) | 论文 | 以可编辑计算笔记本统一数据准备、查询和制图，通过企业知识与智能体间的信息共享贯通 BI 工作流。 |
| [Datus Agent](#sys-o19) | 项目 | 从指标库匹配业务问题，缺少适用指标时说明原因。 |
| [DB-GPT](#sys-o01) | 项目 | 将版本化的指标定义与可复用的分析流程结合，保留查询和结果表。 |
| [DeepAnalyze](#sys-p122) | 论文 | 先训练读表、推理和编程，再让模型根据代码执行反馈规划后续分析并生成报告。 |
| [DeepAnalyze](#sys-o22) | 项目 | 对多个 CSV 和 Excel 文件执行数据准备、建模和可视化。 |
| [DocETL](#sys-o13) | 项目 | 用提示词和输出字段定义文档处理流程，按质量与成本比较不同方案。 |
| [DoorDash Vera](#sys-i15) | 报告 | 由业务负责人审核测试题，检查智能体能否选对表和指标定义。 |
| [FLINT](#sys-p20) | 论文 | 通过实体键值查找、相似 SQL 模板检索和外键链筛选，解决金融数据库中的不透明 ID 与复杂多表关联问题。 |
| [Google Cloud](#sys-i19) | 报告 | 模拟口径冲突与重复数据，检查测试题能否识别常见错误。 |
| [Google Cloud](#sys-i20) | 报告 | 用目录关联指标公式、底表和连接路径，在不同环境部署智能体。 |
| [LangChain](#sys-o10) | 项目 | 提供列出表、查看结构、检查 SQL 和执行查询四种工具。 |
| [Lightdash](#sys-o24) | 项目 | 让仪表盘和分析智能体共用 dbt 或 YAML 中的指标定义。 |
| [LinkedIn](#sys-p22) | 论文 | 将企业元数据、历史 SQL、文档和代码构建为知识图谱，供查询智能体检索上下文、生成和修复 SQL。 |
| [LlamaIndex](#sys-o09) | 项目 | 按问题检索相关表，再用查询得到的实体检索文档。 |
| [Looker](#sys-i04) | 报告 | 把业务用语映射到 LookML 维度与度量，遇到歧义时抽样或追问。 |
| [MCP Toolbox for Databases](#sys-o25) | 项目 | 把数据库连接和参数化查询封装成可复用的工具。 |
| [Meta](#sys-i25) | 报告 | 根据访问目的和数据所有方的规则决定是否允许预览。 |
| [MetricFlow](#sys-o11) | 项目 | 根据指标、维度和时间范围规划连接与聚合，生成 SQL。 |
| [Microsoft Fabric](#sys-i05) | 报告 | 限定可查询的数据源，配置 SQL 示例和预设 DAX 查询。 |
| [Microsoft Fabric](#sys-i06) | 报告 | 从业务实体定位底层表，在运行记录中排查映射错误。 |
| [MindsDB](#sys-o08) | 项目 | 将计算下推到各数据源，在本地合并跨库结果。 |
| [nao](#sys-i23) | 报告 | 从一个高频问题起步，用参考 SQL 验证业务规则的改动。 |
| [nao](#sys-o20) | 项目 | 联查数仓与本地文件，生成可分享的交互式报表。 |
| [OpenAI](#sys-i21) | 报告 | 从指标追问生成团队可编辑、可刷新的分析看板。 |
| [OpenAI Data Agent](#sys-i11) | 报告 | 追溯建表代码，区分字段相似、统计范围不同的数据表。 |
| [Oracle Select AI](#sys-i08) | 报告 | 通过外键元数据和业务视图减少多表查询中的错误连接。 |
| [Palantir AIP Analyst](#sys-i07) | 报告 | 沿本体关系查找对象，对对象集进行分组和汇总。 |
| [PandasAI](#sys-o07) | 项目 | 用自然语言查询数据框，借助 DuckDB 和 Python 生成图表。 |
| [QwenPaw-Data](#sys-p74) | 论文 | 用 DataBridge 组织数据证据、Skill-Hub 沉淀专家方法、Host 执行分析并保存产物，将反馈持续转化为可复用知识。 |
| [Semantic Model Generator](#sys-o35) | 项目 | 从 Snowflake 表和视图生成语义模型草稿，现已由 Snowsight 原生工具接替。 |
| [SiriusBI](#sys-p107) | 论文 | 结合对话历史和业务知识澄清用户意图，再生成 SQL 并调用分析工具。 |
| [Snowflake Cortex Analyst](#sys-i01) | 报告 | 把审核过的问题和 SQL 存入语义模型，追踪后续查询参考了哪个示例。 |
| [Snowflake Cortex Analyst](#sys-i09) | 报告 | 评测前移除待测试的示例，修改语义视图后复测同一批问题。 |
| [SQLBot](#sys-o23) | 项目 | 补全多轮提问中的分析意图，匹配术语、数据表和查询示例。 |
| [TiInsight](#sys-p108) | 论文 | 把列、表和库的摘要用于问题澄清、SQL 生成与图表选择。 |
| [Uber QueryGPT](#sys-i24) | 报告 | 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 |
| [Vanna](#sys-o05) | 项目 | 根据用户组控制工具访问，支持查询结果导出和绘图。 |
| [WrenAI](#sys-o02) | 项目 | 用 MDL 定义指标与表关系，将逻辑查询转换成目标数据库方言。 |

</details>

<a id="sys-p21"></a>

## ADEPT-SQL

**[ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases](papers.md#p21)**

**ACL System Demonstrations 2025** · Paper

ADEPT-SQL 面向企业数据库中的专业术语、复杂表结构和模型计算成本问题。系统依次进行领域术语扩展、相关表列匹配和历史查询检索，再将表结构提示、术语消歧和相似 SQL 示例组合起来，引导较小的开源模型生成查询。作者在石油工程领域的真实数据库上评测执行准确率。

[![ADEPT-SQL: A High-performance Text-to-SQL Application for Real-World Enterprise-Level Databases · 图 1](../assets/papers/P21_fig1.png)](https://aclanthology.org/2025.acl-demo.27.pdf#page=2)

> **读图**　图 1 中，示例检索是否命中决定后续提示的内容。命中时带入历史问答，未命中时采用有针对性的零样本提示。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2025.acl-demo.27/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-p52"></a>

## Analytic Agent

**[Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs](papers.md#p52)**

**arXiv 2026** · Paper

企业限制直接访问数据库时，Analytic Agent 通过已有分析 API 回答指标查询和趋势分析问题。它从用户有权访问的组织目录中匹配团队或部门，选择接口，用日期函数处理时间范围，再构造和校验请求。系统将返回值整理成表格，按需生成图表，并按企业策略隐藏敏感信息。

[![Beyond Text-to-SQL: An Agentic LLM System for Governed Enterprise Analytics APIs · 图 2](../assets/papers/P52_fig2.png)](https://arxiv.org/pdf/2605.21027#page=2)

> **读图**　图 2 中，请求校验失败会退回接口选择步骤。通过校验的请求才会进入取数与绘图流程。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2605.21027) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-i03"></a>

## BigQuery

**[Conversational analytics overview](reports.md#i03)**

报告 · Google Cloud

BigQuery 建议先把关联表连接成视图，减少智能体猜错连接条件的机会。配置业务上下文时，优先提供已验证查询，让匹配的问题直接执行预设 SQL，再用术语表把业务概念对应到具体列，用自然语言指令规定财务日历等通用规则。若多个团队对同一指标的定义有分歧，可拆分智能体，避免指令冲突。

[![](../assets/icons/file.svg) 报告原文](https://docs.cloud.google.com/bigquery/docs/conversational-analytics) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

[↑ 返回系统目录](#top)

<a id="sys-i18"></a>

## BigQuery / Looker

**[New AI agent observability and governance across BigQuery and Looker](reports.md#i18)**

报告 · Google Cloud

Google Cloud 将智能体运行监测与对话审计分开。内置智能体的脱敏追踪不含提示词和生成的 SQL，按智能体启用的会话日志遇到受行列策略保护的数据源时会跳过该轮。团队可在 BigQuery 和 Looker 查看延迟与用量，按预估扫描量拦截超限查询，并将 Prism 上线前评测结果与生产日志对照。

[![New AI agent observability and governance across BigQuery and Looker · 核心图](../assets/reports/I18.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/1_-_Unified_Agent_Observability_Framework_.max-1600x1600.png)

[![](../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-p59"></a>

## ByteDance

**[Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes](papers.md#p59)**

**arXiv 2026** · Paper

字节跳动以版本化领域知识定义证据、计划和结果三类契约，分别检查诊断依据是否充分、分析计划是否合法以及任务是否真正完成。系统按检查结果补取证据或修订计划，必要时由人授权操作；分析任务中，模型使用 Pacta 领域语言表达计划，编译器依据受信任的指标、维度和统计粒度定义确定性生成 SQL，最终以结果条件判断任务是否完成。

[![Building a Contract-Guided Agent for Big Data at ByteDance: Evidence, Plans, and Verified Outcomes · 图 1](../assets/papers/P59_fig1.png)](https://arxiv.org/pdf/2612.10222#page=5)

> **读图**　图 1 中的检查状态决定下一步是补充证据、修改计划还是结束。虚线回路标出了允许重试的位置。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2612.10222) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [数据管理](topics/management.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-i12"></a>

## Claude Tag

**[Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions](reports.md#i12)**

报告 · Anthropic

Slack 用户往往只看到一两个数字，难以察觉指标口径已变。Anthropic 让 Claude Tag 每次会话重读数据仓库项目中的技能文件，按团队约定做漏斗分析或预测，并检索同期故障记录解释指标波动。团队限制共享服务账号可读的表和列，按业务域跟踪经语义层查询的比例，借此发现过时的技能或尚未覆盖的问题。

[![Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions · 核心图](../assets/reports/I12.png)](https://assets.claude.com/6b2efdbb4fb54c3220f5c57ab7db76ec0e2fdf38.png)

[![](../assets/icons/file.svg) 报告原文](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-o12"></a>

## **[Cube](projects.md#o12)**

项目

Cube Core 将指标、维度、表间关联和访问规则写入共享语义模型，BI 工具、应用和智能体可通过 SQL、REST 或 GraphQL 复用同一套业务定义。处理 REST 查询时，编译器根据度量能否累加、维度是否齐全和时间粒度是否兼容，判断能否从预聚合表计算结果，再生成 SQL 和参数交给执行层。

[![Cube · 核心图](../assets/projects/O12.png)](https://raw.githubusercontent.com/cube-js/cube/f792d845370a8d629d4065db44fc01d59e5433ef/.github/assets/cube-core-schema.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/cube-js/cube) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-p57"></a>

## D-Bot

**[D-Bot: Database Diagnosis System using Large Language Models](papers.md#p57)**

**PVLDB 2024** · Paper

D-Bot 接收数据库告警，结合异常时段的运行指标和查询日志查找根因。系统先从诊断文档整理知识并登记工具，再按告警为不同领域的智能体检索相关知识与工具。各智能体用树搜索比较诊断路径，遇到多重原因时交叉复核，汇总证据、根因和处理建议形成报告。

[![D-Bot: Database Diagnosis System using Large Language Models · 图 3](../assets/papers/P57_fig3.png)](https://arxiv.org/pdf/2312.01454#page=4)

> **读图**　图 3 左侧准备文档和工具，中间按告警选择诊断路径。右侧的多位专家在汇总报告前交叉核对各自找到的原因。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.14778/3675034.3675043) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TsinghuaDatabaseGroup/DB-GPT) · [数据管理](topics/management.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-i17"></a>

## Data Agent Kit

**[Agentic data science with the Data Agent Kit](reports.md#i17)**

报告 · Google Cloud

文章以支付欺诈复核为例，展示如何用 Data Agent Kit 将手动分析改为每日任务。智能体生成 PySpark 笔记本和 dbt 项目，开发者审核去重与关联逻辑，用有标签的交易训练随机森林。工具将 YAML 定义转成 Airflow DAG，每日导入、清洗数据并复用模型评分，将欺诈概率达到 50% 的无标签交易写入 Spanner 供人工复核。

[![Agentic data science with the Data Agent Kit · 核心图](../assets/reports/I17.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/5_spanner_results.max-1800x1800.png)

[![](../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md)

---

<a id="sys-o33"></a>

**[Data Agent Kit](projects.md#o33)**

项目

Data Agent Kit 为编程智能体提供 Google 数据云技能和 MCP 工具，可按自然语言要求生成 dbt 转换、BigQuery SQL 和建模笔记本。对需要反复查看查询结果的分析，技能要求智能体在能执行单元时逐步核对输出，再决定下一步。独立文件模式下，插件先写完整笔记本，等用户运行并保存后再读取结果、定位错误。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-i16"></a>

## Data Agent MNIST

**[The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents](reports.md#i16)**

报告 · ClickHouse

ClickHouse 从内部分析助手的日志中筛出 201 道业务题，把脱敏后的实体植入保留原表关系的合成数仓，让 29 个模型自行找表、多轮查询。三种模型独立求解，以多数一致的结果为参考。评审团结合结果集比对和文字答案判分，团队再按轮次、耗时和估算费用比较模型，并检查模型是否查到目标表、分析计划是否出错。

[![The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents · 核心图](../assets/reports/I16.png)](https://clickhouse.com/uploads/jury_scoring_136c3e4d58.png)

[![](../assets/icons/file.svg) 报告原文](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="sys-o32"></a>

**[Data Agent MNIST](projects.md#o32)**

项目

Data Agent MNIST 让团队用自己的数仓快照和业务问题比较查询智能体。三个标注模型分别多轮查库，至少两个模型的结果集匹配时，系统才从中选取参考回答。评分时先对齐列名和数据行，再把数值比对结果交给不同厂商的模型，结合文字回答投票。项目附两个示例数仓，实际评测所需的问题和快照由使用者提供。

[![Data Agent MNIST · 核心图](../assets/projects/O32.png)](https://raw.githubusercontent.com/ClickHouse/data-agent-mnist/a3c85e82ba47543a557c331e735336cdf6e9a5a9/docs/judge-panel.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/ClickHouse/data-agent-mnist) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-o34"></a>

## **[Data Formulator](projects.md#o34)**

项目

Data Formulator 把分析问题、派生表和可编辑图表串成可分支的 Data Thread。分析者可以回到同一步提出不同问题，并排比较结果。智能体提交 Python 数据转换代码和图表规格，运行时执行后把结果摘要或错误交回智能体，供它决定下一步。生成报告时可按标识引用本轮图表。

[![Data Formulator · 核心图](../assets/projects/O34.png)](https://raw.githubusercontent.com/microsoft/data-formulator/5477f0e236426dc8f74a498ec400414fba7fbc0f/public/data-formulator-screenshot.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/microsoft/data-formulator) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-i02"></a>

## Databricks Genie

**[Curate an effective Genie Agent](reports.md#i02)**

报告 · Databricks

Databricks 建议从少量表和常见业务问题入手配置 Genie Agent。用列描述和同义词帮助 Genie 选列，用知识库中的 SQL 表达式统一指标和筛选口径，再用完整查询示范复杂问法。对于销售分析缺少时间范围等情况，用文字规定何时追问。配置者检查生成的 SQL，将审核过的问题及不同问法用于回归测试。

[![](../assets/icons/file.svg) 报告原文](https://docs.databricks.com/aws/en/genie-agents/best-practices) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-o18"></a>

## DataFoundry

**[DataFoundry / DataGallery DataAgent](projects.md#o18)**

项目

DataFoundry 是面向多源数据分析的工作台。智能体先查看表结构，再由 Data Gateway 检查并执行只读 SQL。后端保存运行事件、SQL 审计记录和结果表，用户可以从检查点分支，保留原分析路径。选中表格局部追问时，后端核对会话，从结果预览中提取所选行列，连同列名和预览行数交给模型。

[![DataFoundry / DataGallery DataAgent · 核心图](../assets/projects/O18.png)](https://raw.githubusercontent.com/datagallery-ai/DataAgent/5cf7d364e2eddf69f84a1ac2eb0a606e069c67a4/docs/assets/readme/runtime-flow.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/datagallery-ai/DataAgent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-o04"></a>

## **[Dataherald](projects.md#o04)**

项目

Dataherald 提供面向关系数据库的自然语言转 SQL 接口。引擎按数据库连接检索相似问题及其示例 SQL，并取回管理员指令。选表工具按问题与表描述的向量相似度筛选候选表，再调整示例 SQL 引用表的相关性分数。智能体可查看表结构、核对字段取值，并根据试执行报错修改查询。

[![Dataherald · 核心图](../assets/projects/O04.png)](https://raw.githubusercontent.com/Dataherald/dataherald/f8946182e6db55522b88cd5a831c788339b8fc42/services/engine/docs/architecture.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Dataherald/dataherald) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-i22"></a>

## DataHub Analytics Agent

**[Introducing DataHub Analytics Agent](reports.md#i22)**

报告 · DataHub

为减少 SQL 能执行却用错收入口径或查到过期数据的情况，DataHub Analytics Agent 在生成 SQL 前通过 MCP 和 Agent Context Kit 查询企业目录，按术语表解释指标，优先选取文档齐全、负责人活跃的表，并在数据过期时提示用户。对话中遇到未定义的术语或缺失的表说明时，智能体向目录提交草案，供数据团队审核。

[![](../assets/icons/file.svg) 报告原文](https://datahub.com/blog/datahub-analytics-agent/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="sys-o21"></a>

**[DataHub Analytics Agent](projects.md#o21)**

项目

DataHub Analytics Agent 将自然语言问题转成 SQL，交给数据仓库执行，再根据结果生成图表。接入可选的 DataHub 目录后，智能体可检索指标定义，核对文档推荐的表与实际字段。若用户在对话中纠正了口径，智能体还可据此提议修订文档，经用户确认后写回目录，供后续查询检索。

[![DataHub Analytics Agent · 核心图](../assets/projects/O21.png)](https://raw.githubusercontent.com/datahub-project/analytics-agent/90e34d49742852cd70b8ec506ba0ffaa1fe1bf90/docs/analytics-agent.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/datahub-project/analytics-agent) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-p51"></a>

## DataLab

**[DataLab: A Unified Platform for LLM-Powered Business Intelligence](papers.md#p51)**

**ICDE 2025** · Paper

DataLab 把数据准备、查询、分析和制图放在同一本可编辑的计算笔记本中。平台从历史脚本和数据血缘中提取业务知识，结合企业术语构建知识图谱，供各任务智能体查阅。智能体通过共享缓冲区交换中间结果，按单元格依赖选择上下文，用户可以修改生成的 SQL、Python 代码或图表后继续分析。

[![DataLab: A Unified Platform for LLM-Powered Business Intelligence · 图 1](../assets/papers/P51_fig1.png)](https://arxiv.org/pdf/2412.02205#page=3)

> **读图**　图 1 上层展示不同智能体操作的笔记本，下层说明领域知识、通信和单元格依赖怎样决定它们能读取哪些上下文。

[![](../assets/icons/file.svg) 论文原文](https://doi.org/10.1109/ICDE65448.2025.00326) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

[↑ 返回系统目录](#top)

<a id="sys-o19"></a>

## **[Datus Agent](projects.md#o19)**

项目

Datus Agent 把表结构、参考 SQL、指标定义和业务规则组织成可检索的知识库，供不同业务域的子智能体生成 SQL、查询指标和制作报表。其中 AskMetrics 优先沿主题树匹配已有指标，核对计算公式与字段含义后选定分组和时间粒度，由 Dosi 编译并执行查询。若现有指标无法回答问题，默认会说明缺口，不自行编写 SQL 补算。

[![Datus Agent · 核心图](../assets/projects/O19.png)](https://raw.githubusercontent.com/Datus-ai/Datus-agent/b3cfce5dff4d9f97872262e6c2b6b142c80680ad/docs/assets/datus_architecture.svg)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Datus-ai/Datus-agent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-o01"></a>

## **[DB-GPT](projects.md#o01)**

项目

DB-GPT 让分析人员把指标口径和分析步骤分别保存为已发布的定义和可复用的工作流。生成 SQL 前，智能体可在当前数据源中查找业务术语，按版本读取指标公式与维度。查询工具检查 SQL 是否只读，执行后将结果预览交给模型，并保留 SQL 和结果表供用户复查。工作流可并行安排趋势分析与数据质量检查，再汇总复核数字。

[![DB-GPT · 核心图](../assets/projects/O01.png)](https://raw.githubusercontent.com/eosphoros-ai/DB-GPT/6b2577eb06beeb22dfbb1b236acb8fa55885b83d/assets/readme-en/workflow.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/eosphoros-ai/DB-GPT) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

[↑ 返回系统目录](#top)

<a id="sys-p122"></a>

## DeepAnalyze

**[DeepAnalyze: Agentic Large Language Models for Autonomous Data Science](papers.md#p122)**

**ICML 2026** · Paper

DeepAnalyze 研究如何让模型从原始文件出发，自行安排数据探索、建模和报告撰写。作者先用合成推理轨迹分别训练结构化数据理解、推理和编程，再用多轮环境交互轨迹和强化学习训练这些能力的组合。模型生成 Python 代码后，环境把执行结果传回，模型据此选择下一步操作，直至给出答案或分析报告。

[![DeepAnalyze: Agentic Large Language Models for Autonomous Data Science · 图 2](../assets/papers/P122_fig2.png)](https://raw.githubusercontent.com/mlresearch/v306/main/assets/zhang26aq/zhang26aq.pdf#page=3)

> **读图**　图 2　左侧展示两类合成轨迹如何分别支持单项能力微调和多能力强化训练。右侧以读取 CSV 为例，模型执行代码查看样本行，再根据字段和返回值决定后续分析。

[![](../assets/icons/file.svg) 论文原文](https://proceedings.mlr.press/v306/zhang26aq.html) · [![](../assets/icons/github.svg) 官方代码](https://github.com/ruc-datalab/DeepAnalyze) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="sys-o22"></a>

**[DeepAnalyze](projects.md#o22)**

项目 · [配套论文 · ICML 2026](papers.md#p122)

DeepAnalyze 用 8B 模型根据研究目标和文件清单安排数据准备、建模与可视化。命令行示例中，模型分轮生成 Python 代码，程序在数据目录中执行，把输出或带出错行的异常信息作为下一轮输入。模型据此决定继续探查、修正代码或撰写报告，可将多个 CSV 和 Excel 文件纳入同一次分析。

[![DeepAnalyze · 核心图](../assets/projects/O22.jpg)](https://raw.githubusercontent.com/ruc-datalab/DeepAnalyze/afc697a11675c59683b9f6596c3ab3b3d661182a/assets/deepanalyze.jpg)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/ruc-datalab/DeepAnalyze) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md)

[↑ 返回系统目录](#top)

<a id="sys-o13"></a>

## **[DocETL](projects.md#o13)**

项目 · [配套论文 · PVLDB 2025](papers.md#p43)

DocETL 让用户用提示词和输出字段定义文档处理流程。例如，map 调用模型逐条为工单标注类别和优先级，reduce 按类别分组，再让模型根据组内原文生成摘要。用户还可调用 MOAR 优化器，按自定义指标和调用成本比较改换模型、重写提示词或拆分算子的方案，再执行选定的流程。

[![DocETL · 核心图](../assets/projects/O13.png)](https://raw.githubusercontent.com/ucbepic/docetl/e2aa4caccef6753fc06e4db9eaa923c0ad4b77e1/docs/assets/docetl-overview.svg)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/ucbepic/docetl) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-i15"></a>

## DoorDash Vera

**[Inside Vera, DoorDash’s Data Agent](reports.md#i15)**

报告 · DoorDash · 2026-09-16

DoorDash 的数据源分散，同一指标在不同业务线可能有不同口径。Vera 并行检索业务人员编写的指标说明和已建模的表、字段与关联关系，将查询限制在已验证的数据源内。团队从日常讨论和工单中提炼评测题，由业务负责人审核，用这些题决定新知识何时可以启用，并检查系统是否选对表、答对问题。

[![Inside Vera, DoorDash’s Data Agent · 核心图](../assets/reports/I15.png)](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)

[![](../assets/icons/file.svg) 报告原文](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-p20"></a>

## FLINT

**[From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data](papers.md#p20)**

**EMNLP Industry 2026** · Paper

FLINT 面向复杂金融数据库中业务概念以不透明整数键存储、简单查询也需要多表关联的问题。系统用查找智能体将财务概念映射为参考表中的实际键值，检索专家编写的相似 SQL 模板，并沿外键链筛选相关表列，而非仅依赖名称相似度。作者用同一金融数据库上的两个数据集评测该系统，共涉及 359 个问题。

[![From Benchmarks to Production: A Text-to-SQL System for Complex Financial Data · 图 1](../assets/papers/P20_fig1.png)](https://aclanthology.org/2026.emnlp-industry.42.pdf#page=3)

> **读图**　图 1 的两路检索分别查相似查询与参考表，随后汇合到 SQL 生成。执行报错才会沿虚线回到修订环节。

[![](../assets/icons/file.svg) 论文原文](https://aclanthology.org/2026.emnlp-industry.42/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-i19"></a>

## Google Cloud

**[Frontier and Center: Why your data agents need a “wind tunnel”](reports.md#i19)**

报告 · Google Cloud

Google Cloud 用内部模拟器测试数据智能体能否识别相互矛盾的指标口径。语言模型先把业务规则和员工误解写入蓝图，模拟器再按固定种子重放业务事件，生成数据表并记录注入的重复行等异常。出题程序据此计算参考答案，另跑易错 SQL，确认误用口径或漏掉去重会改变结果。智能体只能通过只读工具查表和检索文档。

[![Frontier and Center: Why your data agents need a “wind tunnel” · 核心图](../assets/reports/I19.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/2_pMgxVcc.max-900x900.png)

[![](../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="sys-i20"></a>

**[What’s new with Google Data Cloud](reports.md#i20)**

报告 · Google Cloud

Google Cloud 按周汇总数据产品更新。围绕对话式分析，Knowledge Catalog 把不同平台的指标公式、关联路径和底表组织成上下文图，供智能体查询时复用。团队可将已发布的 BigQuery 智能体配置导出到 Git，用 Cloud Build 跨环境部署。汇总还介绍了用合成数据和参考答案测试智能体、按语义评估 SQL 的方法。

[![](../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-o10"></a>

## LangChain

**[LangChain · SQLDatabaseToolkit](projects.md#o10)**

项目

LangChain 的 SQLDatabaseToolkit 为智能体提供列出可用表、读取表结构与样例行、检查 SQL 和执行查询四种工具。检查工具把 SQL 和数据库方言交给模型，要求它排查空值处理、连接列等常见错误。执行工具独立接收 SQL，返回结果或数据库报错。遇到未知列时，智能体可重查表结构，修改语句后重试。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/langchain-ai/langchain) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-o24"></a>

## **[Lightdash](projects.md#o24)**

项目

Lightdash 让仪表盘和分析智能体共用 dbt 或 Lightdash YAML 中定义的指标、维度和表连接。智能体选定字段和筛选条件后，查询工具先核对模型，后端再根据所选字段和强制筛选条件确定要连接的表，生成 SQL。核心 BI 可开源自托管，云版提供智能体，自托管实例在生产环境使用该智能体工具需企业订阅。

[![Lightdash · 核心图](../assets/projects/O24.png)](https://raw.githubusercontent.com/lightdash/lightdash/9aa6abcb2972cc00f21cc0bd9209a80723a0b5a1/static/screenshots/lightdash_preview.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/lightdash/lightdash) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-p22"></a>

## LinkedIn

**[Text-to-SQL for Enterprise Data Analytics](papers.md#p22)**

**AAE Workshop @ KDD 2025** · Paper

LinkedIn 将库表元数据、历史查询、内部文档和代码组织成知识图谱，并通过聚类为不同团队和业务域确定相关数据表。查询智能体从图谱检索并排序上下文，生成 SQL，自动修正不存在的引用和语法错误；对话界面同时支持数据发现、查询编写和调试。作者通过内部评测及消融实验分析各组件的贡献。

[![Text-to-SQL for Enterprise Data Analytics · 图 2](../assets/papers/P22_fig2.png)](https://arxiv.org/pdf/2507.14372#page=3)

> **读图**　图 2 中的修复路径取决于错误类型。发现不存在的表或列时，研究智能体会重新查询图谱，补充有效的结构信息。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2507.14372) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-o09"></a>

## LlamaIndex

**[LlamaIndex · SQL 检索与联合查询](projects.md#o09)**

项目

LlamaIndex 的表检索组件把各表的结构和说明建成索引，按问题选出相关表，再把表结构和可选的样例行、列值交给模型生成 SQL，避免把整个库的表结构塞进提示词。联合查询引擎还能用 SQL 查出的实体改写问题，例如先找出人口最多的城市，再查该市的文化活动，最后合并数据库和文档两边的回答。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/run-llama/llama_index) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-i04"></a>

## Looker

**[Conversational Analytics in Looker overview](reports.md#i04)**

报告 · Google Cloud

Looker 对话分析让 Gemini 根据 LookML 字段定义和智能体指令，把业务用语映射到维度与度量。遇到“NY”这类可能指城市或州的取值，智能体可抽样检查字段或向用户追问。智能体选定字段、筛选条件、排序和返回条数后，Looker 按模型中的关联、聚合和权限规则生成并执行查询，再由 Gemini 解读结果。

[![](../assets/icons/file.svg) 报告原文](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-o25"></a>

## **[MCP Toolbox for Databases](projects.md#o25)**

项目

MCP Toolbox 把数据库连接和工具定义集中在服务端，多个智能体可以复用同一套查询。以 PostgreSQL 为例，开发者可把酒店名称匹配规则写入 SQL，智能体只传酒店名，服务端按声明绑定参数并通过连接池执行。开发助手还可加载另一组工具，自行提交 SQL、检查查询计划或查看锁。

[![MCP Toolbox for Databases · 核心图](../assets/projects/O25.png)](https://github.com/googleapis/mcp-toolbox/blob/5224f42ed68e70309192d64c98d890af16bf8454/docs/en/documentation/introduction/architecture.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/googleapis/mcp-toolbox) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [数据管理](topics/management.md)

[↑ 返回系统目录](#top)

<a id="sys-i25"></a>

## Meta

**[Creating AI agent solutions for warehouse data access and security](reports.md#i25)**

报告 · Meta

跨团队探索数据时，用户往往只需查看少量记录，按团队角色审批却难以判断这次访问的用途。Meta 让使用方智能体结合近期活动、个人资料和查询形式推断任务，所有方智能体据此查阅表列说明与操作规程，给出预览决定及理由。系统按每日访问额度和风险规则约束预览，并用历史请求做每日回归评测。

[![Creating AI agent solutions for warehouse data access and security · 核心图](../assets/reports/I25.png)](https://engineering.fb.com/wp-content/uploads/2025/07/image12.png)

[![](../assets/icons/file.svg) 报告原文](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-o11"></a>

## **[MetricFlow](projects.md#o11)**

项目

MetricFlow 是配合 dbt 项目使用的指标查询编译库。调用方指定指标、分组维度和时间范围，编译器依据语义模型寻找能提供指标输入的数据源，排除无法关联所需维度的方案，优先选择连接次数少的方案。它把连接、聚合和指标计算组织成数据流计划，优化后生成目标数据库方言的 SQL。

[![MetricFlow · 核心图](../assets/projects/O11.png)](https://raw.githubusercontent.com/dbt-labs/metricflow/4dd212bdeac462b70c968410666d0f3ffc815ce8/assets/example_plan.svg)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/dbt-labs/metricflow) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

[↑ 返回系统目录](#top)

<a id="sys-i05"></a>

## Microsoft Fabric

**[Add and configure data sources in Fabric data agent](reports.md#i05)**

报告 · Microsoft

Microsoft Fabric Data Agent 最多可组合五个数据源。指南按六类来源说明如何选源、限定查询范围和配置示例。SQL 服务按向量相似度检索问句与 SQL 示例，辅助生成 T-SQL。Power BI 语义模型的预览配置则允许在问题匹配时直接运行预写的 DAX。使用本体时，智能体依据实体绑定定位底层来源，由该来源按提问者权限执行查询。

[![](../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="sys-i06"></a>

**[Use Ontology as context in Fabric data agent](reports.md#i06)**

报告 · Microsoft

用户按业务术语提问时，Fabric 数据智能体通过只读本体中的实体、同义词和绑定关系定位底层数据源，生成 SQL、KQL 或 DAX，由数据源按提问者权限执行。若查询选错表，可将运行步骤中的查询与下载的本体上下文对照，检查实体映射。共享定义需在本体中修改，刷新后再测试。

[![Use Ontology as context in Fabric data agent · 核心图](../assets/reports/I06.png)](https://learn.microsoft.com/en-us/fabric/data-science/media/data-agent-ontology-as-context/view-run-steps.png)

[![](../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-o08"></a>

## MindsDB

**[MindsDB · MindsHub 查询引擎](projects.md#o08)**

项目

MindsHub 工作台通过 MindsDB 查询引擎访问多个数据源。引擎把一条 SQL 拆成执行步骤，将数据源能处理的计算下推给原生引擎。跨库连接只能部分下推时，执行器从各源取回结果，按表别名区分同名列，再在本地按连接条件合并数据。源端不支持的语法仍可能报错。

[![MindsDB · MindsHub 查询引擎 · 核心图](../assets/projects/O08.png)](https://raw.githubusercontent.com/mindsdb/data-vault/37ccd07febc9c4a20bd5c1fcd4f677efac553dc9/docs/assets/mindsdb-fqe.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/mindsdb/mindshub) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-i23"></a>

## nao

**[How to Build Your In-House Analytics Agent Fully with Open Source](reports.md#i23)**

报告 · nao

nao 的自建分析智能体指南建议从一个高频业务问题和 5 至 10 张表起步，整理表结构、样本行、dbt 模型、关联规则和指标口径。团队把真实问题和参考 SQL 配成测试用例，每次改动上下文后重跑，比较各类问题的准确率、耗时和成本。若移除规则文件后表现更好，就清理或重写规则。上线后再把失败对话补入测试集。

[![](../assets/icons/file.svg) 报告原文](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="sys-o20"></a>

**[nao](projects.md#o20)**

项目

nao 让数据团队把数仓元数据、dbt 项目和业务规则整理成分析智能体可读的文件。用户在对话中提问，智能体可调用数仓查询，再用本地 DuckDB 联查已有结果与文件，并将分析做成可分享的交互式报表。团队修改上下文后，可用预设问题重跑测试，将实际结果与参考 SQL 的查询结果比对。

[![nao · 核心图](../assets/projects/O20.png)](https://raw.githubusercontent.com/getnao/nao/212d8d477bb36e0785f961c9aea0debe3dadbb83/.github/images/nao_UI.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/getnao/nao) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-i21"></a>

## OpenAI

**[Now everyone can put data to work](reports.md#i21)**

报告 · OpenAI

ChatGPT Work 的 Data agent 让业务人员在对话中追查指标变化。它结合获准连接的数据源和企业文档，借助 dbt、已有 BI 看板等提供的指标定义和数据关系解释结果，查询沿用连接账户的表、行、列权限。用户可追问并查看证据，把分析转成团队能编辑、刷新和共享的交互式看板。

[![](../assets/icons/file.svg) 报告原文](https://openai.com/index/put-data-to-work/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-i11"></a>

## OpenAI Data Agent

**[Inside OpenAI’s in-house data agent](reports.md#i11)**

报告 · OpenAI

相似数据表可能只在流量范围上有差别，单看字段和历史查询很难选对。OpenAI 的内部数据智能体用 Codex 追溯建表代码，每天将提取的口径、表使用记录和专家注释合并建索引。分析时按需检索，遇到意外空结果就检查连接和筛选条件，修正后重试。团队用人工编写的参考 SQL 及其执行结果持续检查回归。

[![Inside OpenAI’s in-house data agent · 核心图](../assets/reports/I11.png)](https://images.ctfassets.net/kftzwdyauwt9/1ZQ17A7DpqoQwM5FY5mPQb/db3ec91b07b5c4760d212fb918df53f7/oai_in-house_data_agent_How_it_works_desktop-light.svg?w=1800&fm=png)

[![](../assets/icons/file.svg) 报告原文](https://openai.com/index/inside-our-in-house-data-agent/) · [中文原文](https://openai.com/zh-Hans-CN/index/inside-our-in-house-data-agent/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-i08"></a>

## Oracle Select AI

**[Best Practices for SQL Generation with Select AI](reports.md#i08)**

报告 · Oracle

Oracle Select AI 指南区分了两类多表查询问题。模型看不到表间关系时，可在 AI 配置中开启主外键元数据。若模型仍反复选错连接条件，可从 V$SQL 找出常用连接，按业务规则写入视图，并把常用指标公式定义为视图列。大型数据库还可按问题检索相关对象，给用户提问和模型回复留出上下文空间。

[![](../assets/icons/file.svg) 报告原文](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-i07"></a>

## Palantir AIP Analyst

**[AIP Analyst • Capabilities](reports.md#i07)**

报告 · Palantir

Palantir AIP Analyst 可按名称、别名或描述查找本体中的对象类型，沿关系查找关联对象，形成对象集后执行分组聚合或 SQL 查询。需要分析底层数据时，可按对象类型找到支撑数据集，将查询结果接入后续 SQL。用户能逐项开关工具，智能体也能按类别调整工具，并在问题含糊时追问。

[![AIP Analyst • Capabilities · 核心图](../assets/reports/I07.png)](https://www.palantir.com/docs/resources/foundry/aip-analyst/aip-analyst-tools.png)

[![](../assets/icons/file.svg) 报告原文](https://www.palantir.com/docs/foundry/aip-analyst/capabilities) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)

<a id="sys-o07"></a>

## **[PandasAI](projects.md#o07)**

项目

PandasAI 让用户用自然语言查询一个或多个数据框并生成图表。模型根据表信息和问题编写 Python 代码，按提示用 SQL 完成关联、分组和聚合。程序检查代码中是否调用指定的查询函数，对普通数据框用 DuckDB 执行查询。若执行或解析结果时报错，系统会把代码和异常信息交回模型修改，在重试次数内重新执行。

[![PandasAI · 核心图](../assets/projects/O07.png)](https://raw.githubusercontent.com/Sinaptik-AI/pandas-ai/bbbb771d31062d81f6fa19bafb40620d5cbe48f4/assets/histogram-chart.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Sinaptik-AI/pandas-ai) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-p74"></a>

## QwenPaw-Data

**[QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report)](papers.md#p74)**

**arXiv 2026** · Paper

QwenPaw-Data 将企业数据分析拆分为三个协作子系统：DataBridge 以元数据图、知识图和执行轨迹图提供业务语义与证据；Skill-Hub 将专家分析方法封装成可复用、可验证的技能；Host 在可控运行环境中组织执行并保存分析产物。系统将语义、方法、轨迹和反馈持续沉淀回知识资产，支撑后续分析任务，作者在阿里巴巴内部场景及公开评测中验证该架构。

[![QwenPaw-Data: Bridging Facts, Methodology, and Execution for Autonomous Enterprise Data Analytics (Technical Report) · 图 1](../assets/papers/P74_fig1.png)](https://arxiv.org/pdf/2607.11019#page=7)

> **读图**　图 1 中，DataBridge 提供证据，Skill-Hub 提供分析方法。Host 负责调度两者，并在流程中断后恢复执行。

[![](../assets/icons/file.svg) 论文原文](https://arxiv.org/abs/2607.11019) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

[↑ 返回系统目录](#top)

<a id="sys-o35"></a>

## **[Semantic Model Generator](projects.md#o35)**

项目

Semantic Model Generator 从 Snowflake 表和视图生成供 Cortex Analyst 使用的 YAML 语义模型草稿。程序按列类型划分维度、时间维度和度量，缺少注释时调用 Cortex 起草说明。用户再补充利润公式等业务定义。该版 README 注明，Snowsight 原生语义视图生成器已取代这款 Streamlit 应用。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Snowflake-Labs/semantic-model-generator) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

[↑ 返回系统目录](#top)

<a id="sys-p107"></a>

## SiriusBI

**[SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence](papers.md#p107)**

**PVLDB 2025** · Paper

用户连续问数时，常省略上一轮的筛选条件或使用含义不明确的业务术语。SiriusBI 从对话中补齐条件，检索业务知识并按需追问，再根据领域和标注数据选择直接生成 SQL 或先构造语义表示。分析模块根据查询结果拆分任务，调用统计和预测工具生成报告。

[![SiriusBI: A Comprehensive LLM-Powered Solution for Data Analytics in Business Intelligence · 图 2](../assets/papers/P107_fig2.png)](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf#page=3)

> **读图**　图 2　上方从对话补全走向意图澄清，中间的知识库为选表和查询提供业务定义。下方将 SQL 结果交给数据准备与分析工具。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf) · [![](../assets/icons/github.svg) 官方代码](https://github.com/TencentBigData-SiriusAI/SiriusBI) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-i01"></a>

## Snowflake Cortex Analyst

**[Cortex Analyst Verified Query Repository](reports.md#i01)**

报告 · Snowflake

Snowflake Cortex Analyst 将用户问题和经核验的 SQL 成对保存在语义模型的 verified_queries 中。SQL 必须引用模型定义的逻辑表和列，以便沿用模型中的指标口径。维护者检查查询及结果，修正并重跑后再保存。遇到相似问题时，系统参考库中示例生成 SQL，调用方可从 API 响应的 confidence 字段追溯所用示例。

[![](../assets/icons/file.svg) 报告原文](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="sys-i09"></a>

**[Cortex Analyst evaluations](reports.md#i09)**

报告 · Snowflake

Snowflake 用语义视图中的已验证查询评测 Cortex Analyst。为避免直接命中参考答案，系统从临时视图中移除入选的问句与 SQL，保留其余示例引导生成。评判模型对照生成查询与参考查询的执行结果打分。修改语义视图后，团队可在同一题集上复测，逐条检查哪些原先答对的问题改后答错了。

[![](../assets/icons/file.svg) 报告原文](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-o23"></a>

## **[SQLBot](projects.md#o23)**

项目

SQLBot 将对话中的追问补全为本轮分析意图，用提取的业务词及同义词匹配数据表，再用完整意图检索相似问法及对应的 SQL 示例。模型结合表结构、术语和示例生成 SQL。后端从语句中解析实际引用的表，在启用清单检查时核对访问范围，再按请求返回 SQL、查询结果或图表。

[![SQLBot · 核心图](../assets/projects/O23.png)](https://github.com/user-attachments/assets/8bc40db1-2602-4b68-9802-b9be36281967)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/dataease/SQLBot) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

[↑ 返回系统目录](#top)

<a id="sys-p108"></a>

## TiInsight

**[Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models](papers.md#p108)**

**PVLDB 2025** · Paper

面对陌生数据库，TiInsight 先从列到表再到整个库逐层归纳数据含义。系统用这些摘要识别歧义并拆解问题，筛出相关表列后生成 SQL，再根据执行计划与运行反馈修正查询。TiChart 根据结果列的类型和绘图规则选择图表。

[![Towards Automated Cross-domain Exploratory Data Analysis through Large Language Models · 图 1](../assets/papers/P108_fig1.png)](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf#page=3)

> **读图**　图 1　左侧按列、表、库汇总数据上下文。右侧自下而上展示问题拆解、TiSQL 查询与 TiChart 可视化。

[![](../assets/icons/file.svg) 论文原文](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

[↑ 返回系统目录](#top)

<a id="sys-i24"></a>

## Uber QueryGPT

**[QueryGPT – Natural Language to SQL Using Generative AI](reports.md#i24)**

报告 · Uber

随着 QueryGPT 收录的表和 SQL 示例增多，Uber 发现，直接用用户问题检索相似表结构和示例时，生成的 SQL 准确率下降。团队改为先按业务意图缩小检索范围，再让用户确认候选表，最后裁去宽表中的无关字段。评测时，团队还用人工核定的意图和表替换系统的选择，检查在输入正确的条件下，生成器仍会犯哪些错。

[![QueryGPT – Natural Language to SQL Using Generative AI · 核心图](../assets/reports/I24.png)](https://tb-static.uber.com/prod/udam-assets/5ea07979-5144-470c-917e-21e634154bdd.png)

[![](../assets/icons/file.svg) 报告原文](https://www.uber.com/us/en/blog/query-gpt/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

[↑ 返回系统目录](#top)

<a id="sys-o05"></a>

## Vanna

**[Vanna（原仓库已归档）](projects.md#o05)**

项目

Vanna 2.0 让应用沿用已有登录身份提供自然语言查数。工具注册表按用户组筛选模型可见的工具，执行前再核验权限。模型生成 SQL 后，查询工具把非空 SELECT 结果制成表格，另存 CSV 供绘图工具读取，只将预览和文件名交给模型。工具授权与行级过滤需分开处理，随附的 SQLite 执行器直接执行传入的 SQL。

[![Vanna（原仓库已归档） · 核心图](../assets/projects/O05.png)](https://raw.githubusercontent.com/vanna-ai/vanna/365d0617c1a4567ffee1b19b40c27feb4206bfcf/img/architecture.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/vanna-ai/vanna) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

[↑ 返回系统目录](#top)

<a id="sys-o02"></a>

## **[WrenAI](projects.md#o02)**

项目

WrenAI 为已有智能体提供可共享的业务语义和查询引擎。团队用 MDL 定义模型、指标和表间关系，智能体检索相关定义与已确认的查询示例，针对逻辑模型编写 SQL。WrenAI 的 Rust 引擎展开模型和计算字段，规划器把展开结果写入公用表表达式（CTE），转换成目标数据库的 SQL 方言，再由连接器提交执行。

[![WrenAI · 核心图](../assets/projects/O02.png)](https://raw.githubusercontent.com/Canner/WrenAI/2d0a3b0eca3ee5c4a1e75a21ebf5cb6575496112/misc/wren-ai-architecture.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Canner/WrenAI) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

[↑ 返回系统目录](#top)
