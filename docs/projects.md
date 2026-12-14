<a id="top"></a>

# 开源项目 · Projects

[首页](../README.md) · [系统案例](systems.md) · 共 34 条

[DB-GPT](#o01) · [WrenAI](#o02) · [XiYan-SQL](#o03) · [Dataherald](#o04) · [Vanna（原仓库已归档）](#o05) · [SQLCoder](#o06) · [PandasAI](#o07) · [MindsDB · MindsHub 查询引擎](#o08) · [LlamaIndex · SQL 检索与联合查询](#o09) · [LangChain · SQLDatabaseToolkit](#o10) · [MetricFlow](#o11) · [Cube](#o12) · [DocETL](#o13) · [BIRD-INTERACT](#o14) · [LinkAlign](#o15) · [MARS-SQL](#o16) · [DataFoundry / DataGallery DataAgent](#o18) · [Datus Agent](#o19) · [nao](#o20) · [DataHub Analytics Agent](#o21) · [DeepAnalyze](#o22) · [SQLBot](#o23) · [Lightdash](#o24) · [MCP Toolbox for Databases](#o25) · [APEX-SQL](#o26) · [SquRL](#o27) · [MERIT](#o29) · [DataAgentBench](#o30) · [DataSpace](#o31) · [Data Agent MNIST](#o32) · [Data Agent Kit](#o33) · [Data Formulator](#o34) · [Semantic Model Generator](#o35) · [DiagSQL](#o36)

<a id="o01"></a>

**[DB-GPT](https://github.com/eosphoros-ai/DB-GPT)**

项目

DB-GPT 让分析人员把指标口径和分析步骤分别保存为已发布的定义和可复用的工作流。生成 SQL 前，智能体可在当前数据源中查找业务术语，按版本读取指标公式与维度。查询工具检查 SQL 是否只读，执行后将结果预览交给模型，并保留 SQL 和结果表供用户复查。工作流可并行安排趋势分析与数据质量检查，再汇总复核数字。

[![DB-GPT · 核心图](../assets/projects/O01.png)](https://raw.githubusercontent.com/eosphoros-ai/DB-GPT/6b2577eb06beeb22dfbb1b236acb8fa55885b83d/assets/readme-en/workflow.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/eosphoros-ai/DB-GPT) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="o02"></a>

**[WrenAI](https://github.com/Canner/WrenAI)**

项目

WrenAI 为已有智能体提供可共享的业务语义和查询引擎。团队用 MDL 定义模型、指标和表间关系，智能体检索相关定义与已确认的查询示例，针对逻辑模型编写 SQL。WrenAI 的 Rust 引擎展开模型和计算字段，规划器把展开结果写入公用表表达式（CTE），转换成目标数据库的 SQL 方言，再由连接器提交执行。

[![WrenAI · 核心图](../assets/projects/O02.png)](https://raw.githubusercontent.com/Canner/WrenAI/2d0a3b0eca3ee5c4a1e75a21ebf5cb6575496112/misc/wren-ai-architecture.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Canner/WrenAI) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="o03"></a>

**[XiYan-SQL](https://github.com/XGenerationLab/XiYan-SQL)**

项目

XiYan-SQL 先检索与问题相关的列和值，用 M-Schema 表示筛选后的表结构。多路生成器分别依靠微调学到的语法偏好和检索到的示例生成 SQL。检索示例时，系统把同类实体替换成统一标记，避免地名等词掩盖问题结构。模型依据执行结果或报错修订各条候选，再由专门微调的选择器比较不同结果对应的 SQL。

[![XiYan-SQL · 核心图](../assets/projects/O03.png)](https://raw.githubusercontent.com/XGenerationLab/XiYan-SQL/603dedac706d57ece47bc30d02f90744a537b6a0/XiYan-SQL%E4%B8%AD%E6%96%87%E7%89%88.pdf#page=3)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/XGenerationLab/XiYan-SQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="o04"></a>

**[Dataherald](https://github.com/Dataherald/dataherald)**

项目

Dataherald 提供面向关系数据库的自然语言转 SQL 接口。引擎按数据库连接检索相似问题及其示例 SQL，并取回管理员指令。选表工具按问题与表描述的向量相似度筛选候选表，再调整示例 SQL 引用表的相关性分数。智能体可查看表结构、核对字段取值，并根据试执行报错修改查询。

[![Dataherald · 核心图](../assets/projects/O04.png)](https://raw.githubusercontent.com/Dataherald/dataherald/f8946182e6db55522b88cd5a831c788339b8fc42/services/engine/docs/architecture.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Dataherald/dataherald) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="o05"></a>

**[Vanna（原仓库已归档）](https://github.com/vanna-ai/vanna)**

项目

Vanna 2.0 让应用沿用已有登录身份提供自然语言查数。工具注册表按用户组筛选模型可见的工具，执行前再核验权限。模型生成 SQL 后，查询工具把非空 SELECT 结果制成表格，另存 CSV 供绘图工具读取，只将预览和文件名交给模型。工具授权与行级过滤需分开处理，随附的 SQLite 执行器直接执行传入的 SQL。

[![Vanna（原仓库已归档） · 核心图](../assets/projects/O05.png)](https://raw.githubusercontent.com/vanna-ai/vanna/365d0617c1a4567ffee1b19b40c27feb4206bfcf/img/architecture.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/vanna-ai/vanna) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="o06"></a>

**[SQLCoder](https://github.com/defog-ai/sqlcoder)**

项目

SQLCoder 是 Defog 为自然语言转 SQL 训练的模型系列。示例脚本把带有字段说明和表连接提示的建表语句与问题一起交给 SQLCoder-7B-2，通过束搜索生成一条查询。本地服务则从用户所选表的元数据重建表结构，只把表名、列名和类型写入提示，因此模型看不到用户补充的字段说明。服务调用数据库执行生成的 SQL，返回查询和结果。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/defog-ai/sqlcoder) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="o07"></a>

**[PandasAI](https://github.com/Sinaptik-AI/pandas-ai)**

项目

PandasAI 让用户用自然语言查询一个或多个数据框并生成图表。模型根据表信息和问题编写 Python 代码，按提示用 SQL 完成关联、分组和聚合。程序检查代码中是否调用指定的查询函数，对普通数据框用 DuckDB 执行查询。若执行或解析结果时报错，系统会把代码和异常信息交回模型修改，在重试次数内重新执行。

[![PandasAI · 核心图](../assets/projects/O07.png)](https://raw.githubusercontent.com/Sinaptik-AI/pandas-ai/bbbb771d31062d81f6fa19bafb40620d5cbe48f4/assets/histogram-chart.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Sinaptik-AI/pandas-ai) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="o08"></a>

**[MindsDB · MindsHub 查询引擎](https://github.com/mindsdb/mindshub)**

项目

MindsHub 工作台通过 MindsDB 查询引擎访问多个数据源。引擎把一条 SQL 拆成执行步骤，将数据源能处理的计算下推给原生引擎。跨库连接只能部分下推时，执行器从各源取回结果，按表别名区分同名列，再在本地按连接条件合并数据。源端不支持的语法仍可能报错。

[![MindsDB · MindsHub 查询引擎 · 核心图](../assets/projects/O08.png)](https://raw.githubusercontent.com/mindsdb/data-vault/37ccd07febc9c4a20bd5c1fcd4f677efac553dc9/docs/assets/mindsdb-fqe.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/mindsdb/mindshub) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="o09"></a>

**[LlamaIndex · SQL 检索与联合查询](https://github.com/run-llama/llama_index)**

项目

LlamaIndex 的表检索组件把各表的结构和说明建成索引，按问题选出相关表，再把表结构和可选的样例行、列值交给模型生成 SQL，避免把整个库的表结构塞进提示词。联合查询引擎还能用 SQL 查出的实体改写问题，例如先找出人口最多的城市，再查该市的文化活动，最后合并数据库和文档两边的回答。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/run-llama/llama_index) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="o10"></a>

**[LangChain · SQLDatabaseToolkit](https://github.com/langchain-ai/langchain)**

项目

LangChain 的 SQLDatabaseToolkit 为智能体提供列出可用表、读取表结构与样例行、检查 SQL 和执行查询四种工具。检查工具把 SQL 和数据库方言交给模型，要求它排查空值处理、连接列等常见错误。执行工具独立接收 SQL，返回结果或数据库报错。遇到未知列时，智能体可重查表结构，修改语句后重试。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/langchain-ai/langchain) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="o11"></a>

**[MetricFlow](https://github.com/dbt-labs/metricflow)**

项目

MetricFlow 是配合 dbt 项目使用的指标查询编译库。调用方指定指标、分组维度和时间范围，编译器依据语义模型寻找能提供指标输入的数据源，排除无法关联所需维度的方案，优先选择连接次数少的方案。它把连接、聚合和指标计算组织成数据流计划，优化后生成目标数据库方言的 SQL。

[![MetricFlow · 核心图](../assets/projects/O11.png)](https://raw.githubusercontent.com/dbt-labs/metricflow/4dd212bdeac462b70c968410666d0f3ffc815ce8/assets/example_plan.svg)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/dbt-labs/metricflow) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="o12"></a>

**[Cube](https://github.com/cube-js/cube)**

项目

Cube Core 将指标、维度、表间关联和访问规则写入共享语义模型，BI 工具、应用和智能体可通过 SQL、REST 或 GraphQL 复用同一套业务定义。处理 REST 查询时，编译器根据度量能否累加、维度是否齐全和时间粒度是否兼容，判断能否从预聚合表计算结果，再生成 SQL 和参数交给执行层。

[![Cube · 核心图](../assets/projects/O12.png)](https://raw.githubusercontent.com/cube-js/cube/f792d845370a8d629d4065db44fc01d59e5433ef/.github/assets/cube-core-schema.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/cube-js/cube) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="o13"></a>

**[DocETL](https://github.com/ucbepic/docetl)**

项目 · [配套论文 · PVLDB 2025](papers.md#p43)

DocETL 让用户用提示词和输出字段定义文档处理流程。例如，map 调用模型逐条为工单标注类别和优先级，reduce 按类别分组，再让模型根据组内原文生成摘要。用户还可调用 MOAR 优化器，按自定义指标和调用成本比较改换模型、重写提示词或拆分算子的方案，再执行选定的流程。

[![DocETL · 核心图](../assets/projects/O13.png)](https://raw.githubusercontent.com/ucbepic/docetl/e2aa4caccef6753fc06e4db9eaa923c0ad4b77e1/docs/assets/docetl-overview.svg)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/ucbepic/docetl) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="o14"></a>

**[BIRD-INTERACT](https://github.com/bird-bench/BIRD-Interact)**

项目

BIRD-INTERACT 提供交互式 Text-to-SQL 评测环境。对话模式按固定顺序澄清需求、提交 SQL 和处理追问，智能体模式允许模型在预算内自行选择查文档、试跑 SQL 或询问模拟用户。ADK 版在首轮通过测试后重新执行提交的 SQL 并保存数据库快照，让后续任务能接着使用首轮创建的表或修改的数据。

[![BIRD-INTERACT · 核心图](../assets/projects/O14.png)](https://raw.githubusercontent.com/bird-bench/BIRD-Interact/a0c1eedf9ed47e735687308311ea3d6cd2f32514/materials/workflow.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/bird-bench/BIRD-Interact) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="o15"></a>

**[LinkAlign](https://github.com/Satissss/LinkAlign)**

项目 · [配套论文 · EMNLP 2025](papers.md#p16)

LinkAlign 为多库 Text-to-SQL 提供选库和字段匹配工具。程序先用原问题检索建表语句，再让模型根据命中内容推断缺失信息，补写问题后继续检索。补查时可按文件名排除已命中的库，或只跳过看过的文本块。调用方可用多库模板选出一个库，再把该库的建表语句交给模型，提取生成 SQL 所需的表名和列名。

[![LinkAlign · 核心图](../assets/projects/O15.png)](https://raw.githubusercontent.com/Satissss/LinkAlign/c036f38e0930843de9f000bf69b0bf79df79733a/images/Overview1.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Satissss/LinkAlign) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="o16"></a>

**[MARS-SQL](https://github.com/YangHaolin0526/MARS-SQL)**

项目 · [配套论文 · ICML 2026](papers.md#p31)

MARS-SQL 用多轮数据库交互训练自然语言转 SQL 模型。模型可先发出试探查询，依据执行结果调整下一步，再提交最终 SQL。训练时，程序比较候选与参考查询在同一数据库上返回的行集合，为同题多条轨迹计算奖励。推理时可按执行结果投票，或让生成式奖励模型结合推理记录与执行反馈，按回答“是”的概率挑选候选。

[![MARS-SQL · 核心图](../assets/projects/O16.png)](https://raw.githubusercontent.com/YangHaolin0526/MARS-SQL/0ece2afaba42b66ec99c8cbc3252ea091f1ba4c0/figs/sql_agent0925.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/YangHaolin0526/MARS-SQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="o18"></a>

**[DataFoundry / DataGallery DataAgent](https://github.com/datagallery-ai/DataAgent)**

项目

DataFoundry 是面向多源数据分析的工作台。智能体先查看表结构，再由 Data Gateway 检查并执行只读 SQL。后端保存运行事件、SQL 审计记录和结果表，用户可以从检查点分支，保留原分析路径。选中表格局部追问时，后端核对会话，从结果预览中提取所选行列，连同列名和预览行数交给模型。

[![DataFoundry / DataGallery DataAgent · 核心图](../assets/projects/O18.png)](https://raw.githubusercontent.com/datagallery-ai/DataAgent/5cf7d364e2eddf69f84a1ac2eb0a606e069c67a4/docs/assets/readme/runtime-flow.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/datagallery-ai/DataAgent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="o19"></a>

**[Datus Agent](https://github.com/Datus-ai/Datus-agent)**

项目

Datus Agent 把表结构、参考 SQL、指标定义和业务规则组织成可检索的知识库，供不同业务域的子智能体生成 SQL、查询指标和制作报表。其中 AskMetrics 优先沿主题树匹配已有指标，核对计算公式与字段含义后选定分组和时间粒度，由 Dosi 编译并执行查询。若现有指标无法回答问题，默认会说明缺口，不自行编写 SQL 补算。

[![Datus Agent · 核心图](../assets/projects/O19.png)](https://raw.githubusercontent.com/Datus-ai/Datus-agent/b3cfce5dff4d9f97872262e6c2b6b142c80680ad/docs/assets/datus_architecture.svg)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Datus-ai/Datus-agent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="o20"></a>

**[nao](https://github.com/getnao/nao)**

项目

nao 让数据团队把数仓元数据、dbt 项目和业务规则整理成分析智能体可读的文件。用户在对话中提问，智能体可调用数仓查询，再用本地 DuckDB 联查已有结果与文件，并将分析做成可分享的交互式报表。团队修改上下文后，可用预设问题重跑测试，将实际结果与参考 SQL 的查询结果比对。

[![nao · 核心图](../assets/projects/O20.png)](https://raw.githubusercontent.com/getnao/nao/212d8d477bb36e0785f961c9aea0debe3dadbb83/.github/images/nao_UI.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/getnao/nao) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

报告与文档 [How to Build Your In-House Analytics Agent Fully with Open Source](reports.md#i23)

---

<a id="o21"></a>

**[DataHub Analytics Agent](https://github.com/datahub-project/analytics-agent)**

项目

DataHub Analytics Agent 将自然语言问题转成 SQL，交给数据仓库执行，再根据结果生成图表。接入可选的 DataHub 目录后，智能体可检索指标定义，核对文档推荐的表与实际字段。若用户在对话中纠正了口径，智能体还可据此提议修订文档，经用户确认后写回目录，供后续查询检索。

[![DataHub Analytics Agent · 核心图](../assets/projects/O21.png)](https://raw.githubusercontent.com/datahub-project/analytics-agent/90e34d49742852cd70b8ec506ba0ffaa1fe1bf90/docs/analytics-agent.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/datahub-project/analytics-agent) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

报告与文档 [Introducing DataHub Analytics Agent](reports.md#i22)

---

<a id="o22"></a>

**[DeepAnalyze](https://github.com/ruc-datalab/DeepAnalyze)**

项目 · [配套论文 · ICML 2026](papers.md#p122)

DeepAnalyze 用 8B 模型根据研究目标和文件清单安排数据准备、建模与可视化。命令行示例中，模型分轮生成 Python 代码，程序在数据目录中执行，把输出或带出错行的异常信息作为下一轮输入。模型据此决定继续探查、修正代码或撰写报告，可将多个 CSV 和 Excel 文件纳入同一次分析。

[![DeepAnalyze · 核心图](../assets/projects/O22.jpg)](https://raw.githubusercontent.com/ruc-datalab/DeepAnalyze/afc697a11675c59683b9f6596c3ab3b3d661182a/assets/deepanalyze.jpg)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/ruc-datalab/DeepAnalyze) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md)

---

<a id="o23"></a>

**[SQLBot](https://github.com/dataease/SQLBot)**

项目

SQLBot 将对话中的追问补全为本轮分析意图，用提取的业务词及同义词匹配数据表，再用完整意图检索相似问法及对应的 SQL 示例。模型结合表结构、术语和示例生成 SQL。后端从语句中解析实际引用的表，在启用清单检查时核对访问范围，再按请求返回 SQL、查询结果或图表。

[![SQLBot · 核心图](../assets/projects/O23.png)](https://github.com/user-attachments/assets/8bc40db1-2602-4b68-9802-b9be36281967)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/dataease/SQLBot) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="o24"></a>

**[Lightdash](https://github.com/lightdash/lightdash)**

项目

Lightdash 让仪表盘和分析智能体共用 dbt 或 Lightdash YAML 中定义的指标、维度和表连接。智能体选定字段和筛选条件后，查询工具先核对模型，后端再根据所选字段和强制筛选条件确定要连接的表，生成 SQL。核心 BI 可开源自托管，云版提供智能体，自托管实例在生产环境使用该智能体工具需企业订阅。

[![Lightdash · 核心图](../assets/projects/O24.png)](https://raw.githubusercontent.com/lightdash/lightdash/9aa6abcb2972cc00f21cc0bd9209a80723a0b5a1/static/screenshots/lightdash_preview.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/lightdash/lightdash) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="o25"></a>

**[MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox)**

项目

MCP Toolbox 把数据库连接和工具定义集中在服务端，多个智能体可以复用同一套查询。以 PostgreSQL 为例，开发者可把酒店名称匹配规则写入 SQL，智能体只传酒店名，服务端按声明绑定参数并通过连接池执行。开发助手还可加载另一组工具，自行提交 SQL、检查查询计划或查看锁。

[![MCP Toolbox for Databases · 核心图](../assets/projects/O25.png)](https://github.com/googleapis/mcp-toolbox/blob/5224f42ed68e70309192d64c98d890af16bf8454/docs/en/documentation/introduction/architecture.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/googleapis/mcp-toolbox) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [数据管理](topics/management.md)

---

<a id="o26"></a>

**[APEX-SQL](https://github.com/Tencent/APEX-SQL-Project)**

项目 · [配套论文 · KDD 2026](papers.md#p76)

APEX-SQL 在匹配表列和生成 SQL 时都让智能体查询数据库，检验对字段用途和取值格式的假设。模型先把问题拆成不依赖具体表名的计算步骤，再按表并行探查，汇总证据选出所需字段。生成阶段，程序按计划中的关键词匹配 SQL 编写提示，智能体根据查询结果和报错决定继续探查、修改候选或确认答案。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Tencent/APEX-SQL-Project) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="o27"></a>

**[SquRL](https://github.com/Satissss/SquRL)**

项目

SquRL 训练小型语言模型按问题和数据库模式编排 Text-to-SQL 工作流。模型可以从不同方案中选取解析、生成和优化组件，组合出适合当前问题的流程。训练时先用问题与工作流配对做监督微调，再结合组件列表的格式分和 Squrve 后端的评测分更新策略。推理时，Squrve 的 ForkGatherAgent 探索多条候选流程，由选择器选出最终 SQL。

[![SquRL · 核心图](../assets/projects/O27.png)](https://raw.githubusercontent.com/Satissss/SquRL/8659dbfa3dba990512f423771f92b81fe2514333/assets/overview.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Satissss/SquRL) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="o29"></a>

**[MERIT](https://github.com/YiboWANG214/MERIT)**

项目 · [配套论文 · EMNLP 2026](papers.md#p41)

MERIT 为多轮自然语言转 SQL 智能体训练两套记忆选择器。任务开始时，智能体按用户问题检索完整交互轨迹，参考过去的解题策略。每轮行动前，它结合当前问题、上一轮动作和观察，查找相似情境下的工具调用及结果。两层都先按向量相似度召回候选，再用 PPO 训练的选择器筛选，训练信号分别来自任务最终奖励和过程奖励模型。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/YiboWANG214/MERIT) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="o30"></a>

**[DataAgentBench](https://github.com/ucbepic/DataAgentBench)**

项目 · [配套论文 · EMNLP 2026](papers.md#p15)

DataAgentBench 用 12 个数据集的 54 道题评测跨库问答，要求智能体处理格式不一致的关联键、非结构化文本和领域规则。内置智能体可用只读查询取数，再用容器中的 Python 处理跨库结果。每题有独立校验器，可按题意接受并列答案。榜单先计算每题多次运行的通过率，在各数据集内取平均，再对数据集等权平均。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/ucbepic/DataAgentBench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="o31"></a>

**[DataSpace](https://github.com/HKUSTDial/DataSpace)**

项目 · [配套论文 · arXiv 2026](papers.md#p79)

DataSpace 评测智能体能否从同一任务的表格、数据库、文档和视频中找出证据，合并为完整的 CSV 结果表。评测器忽略列名和列序，按每题规定的类型、单位和精度尝试一一匹配各列，再核对整行及重复次数。只有整表匹配才算答对。410 道题均公开输入，其中 60 道提供参考表和判分配置，可在本地计分。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/HKUSTDial/DataSpace) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="o32"></a>

**[Data Agent MNIST](https://github.com/ClickHouse/data-agent-mnist)**

项目

Data Agent MNIST 让团队用自己的数仓快照和业务问题比较查询智能体。三个标注模型分别多轮查库，至少两个模型的结果集匹配时，系统才从中选取参考回答。评分时先对齐列名和数据行，再把数值比对结果交给不同厂商的模型，结合文字回答投票。项目附两个示例数仓，实际评测所需的问题和快照由使用者提供。

[![Data Agent MNIST · 核心图](../assets/projects/O32.png)](https://raw.githubusercontent.com/ClickHouse/data-agent-mnist/a3c85e82ba47543a557c331e735336cdf6e9a5a9/docs/judge-panel.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/ClickHouse/data-agent-mnist) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

报告与文档 [The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents](reports.md#i16)

---

<a id="o33"></a>

**[Data Agent Kit](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin)**

项目

Data Agent Kit 为编程智能体提供 Google 数据云技能和 MCP 工具，可按自然语言要求生成 dbt 转换、BigQuery SQL 和建模笔记本。对需要反复查看查询结果的分析，技能要求智能体在能执行单元时逐步核对输出，再决定下一步。独立文件模式下，插件先写完整笔记本，等用户运行并保存后再读取结果、定位错误。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) · [数据准备](topics/preparation.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

报告与文档 [Agentic data science with the Data Agent Kit](reports.md#i17)

---

<a id="o34"></a>

**[Data Formulator](https://github.com/microsoft/data-formulator)**

项目

Data Formulator 把分析问题、派生表和可编辑图表串成可分支的 Data Thread。分析者可以回到同一步提出不同问题，并排比较结果。智能体提交 Python 数据转换代码和图表规格，运行时执行后把结果摘要或错误交回智能体，供它决定下一步。生成报告时可按标识引用本轮图表。

[![Data Formulator · 核心图](../assets/projects/O34.png)](https://raw.githubusercontent.com/microsoft/data-formulator/5477f0e236426dc8f74a498ec400414fba7fbc0f/public/data-formulator-screenshot.png)

[![](../assets/icons/github.svg) 项目仓库](https://github.com/microsoft/data-formulator) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="o35"></a>

**[Semantic Model Generator](https://github.com/Snowflake-Labs/semantic-model-generator)**

项目

Semantic Model Generator 从 Snowflake 表和视图生成供 Cortex Analyst 使用的 YAML 语义模型草稿。程序按列类型划分维度、时间维度和度量，缺少注释时调用 Cortex 起草说明。用户再补充利润公式等业务定义。该版 README 注明，Snowsight 原生语义视图生成器已取代这款 Streamlit 应用。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/Snowflake-Labs/semantic-model-generator) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="o36"></a>

**[DiagSQL](https://github.com/MrBlankness/DiagSQL)**

项目 · [配套论文 · NeurIPS 2026](papers.md#p66)

DiagSQL 训练专用模型诊断自然语言转 SQL 时的语义错误。模型结合问题、辅助证据、库表结构和 SQL 执行反馈判断正误，列出错误类型与理由，供 GPT-4o 改写查询。训练时将标签和各项错误的奖励分配给诊断文本中的对应片段，再按错误子类的共现关系调整奖惩。项目分别评测诊断标签准确率和改写前后的查询执行准确率。

[![](../assets/icons/github.svg) 项目仓库](https://github.com/MrBlankness/DiagSQL) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

[↑ 返回页首](#top)
