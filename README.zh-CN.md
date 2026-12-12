<h1 align="center">Awesome Data Agent</h1>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

<p align="center">精选数据智能体领域的研究论文、开源项目、评测基准与工业实践。</p>

在数据管理、准备、查询与分析中，数据智能体能自主规划任务步骤，调用工具执行 SQL 或 Python 代码，并根据执行结果调整计划。

<a id="top"></a>

### 领域入门

从[综述与教程](#guides)了解主要方法，或在[系统与工业实践](docs/systems.md)中查看 Uber 如何选表、DoorDash 如何核验指标。

---

### 核心研究主题

01　**[数据理解与知识对齐](#understanding)**<br>
　　数据发现 · 模式链接 · 上下文工程 · 语义层

02　**[查询生成与结构化推理](#query-generation)**<br>
　　Text-to-SQL · 表格推理与问答 · 查询改写与编译

03　**[自主执行与数据分析](#agentic-analytics)**<br>
　　任务规划 · 工具调用 · 多源分析 · 数据可视化

04　**[可信性与评测](#reliability)**<br>
　　结果验证 · 错误诊断 · 访问控制 · 评测基准

### 扩展领域

[数据准备](#preparation) · [数据管理](#management)

<a id="library"></a>

### 资料索引

按任务浏览可跨主题查找资料。例如，数据查询涵盖选表、SQL 生成和结果验证。

**按类型**　[论文](docs/papers.md) · [报告与文档](docs/reports.md) · [开源项目](docs/projects.md) · [数据集与评测基准](docs/benchmarks.md) · [学习与检索](docs/resources.md)

**按任务**　[数据管理](docs/tasks/management.md) · [数据准备](docs/tasks/preparation.md) · [数据查询](docs/tasks/querying.md) · [数据分析](docs/tasks/analysis.md)

<a id="understanding"></a>

## 数据理解与知识对齐

### 数据库与表发现

- [LlamaIndex](https://github.com/run-llama/llama_index) — 按问题检索相关表，再用查询得到的实体检索文档。 <sub>[详情](docs/projects.md#o09)</sub>

### 表与字段匹配

- [Schema GNN](https://aclanthology.org/P19-1448/) — 沿主外键关系寻找问题没有直接提到的中间表。 <sub>[ACL 2019](docs/papers.md#p04)</sub>
- [RAT-SQL](https://aclanthology.org/2020.acl-main.677/) — 结合问题用词、字段取值与主外键关系，在新库中选表选列。 <sub>[ACL 2020](docs/papers.md#p05)</sub>
- [LinkAlign](https://aclanthology.org/2025.emnlp-main.51/) — 根据检索结果改写问题，从多个相似数据库中选出目标表和字段。 <sub>[EMNLP 2025](docs/papers.md#p16) · [代码](docs/projects.md#o15)</sub>
- [DSR-SQL](https://aclanthology.org/2026.emnlp-main.1688/) — 同时尝试精简和完整的库结构，减少筛表遗漏。 <sub>[EMNLP 2026](docs/papers.md#p18)</sub>
- [DRAG](https://aclanthology.org/2026.findings-emnlp.1971/) — 分别检索表结构和业务知识，检验大规模企业库中的查询生成。 <sub>[Findings of EMNLP 2026](docs/papers.md#p24) · [BIRD-Ent](docs/benchmarks.md#b09) · [Spider-Ent](docs/benchmarks.md#b10)</sub>
- [CHESS](https://arxiv.org/abs/2405.16755) — 检索字段解释和实际取值，筛选大库中的相关表列。 <sub>[arXiv 2024](docs/papers.md#p55)</sub>

### 实体与取值匹配

- [VLD-Bench](https://doi.org/10.1145/3802029) — 测试同一个值换种说法后，模型能否找到数据库里的实际写法。 <sub>[PACMMOD (SIGMOD) 2026](docs/papers.md#p19) · [评测](docs/benchmarks.md#b11)</sub>
- [FLINT](https://aclanthology.org/2026.emnlp-industry.42/) — 把币种、财务指标与报告期映射到参考表中的实际键值。 <sub>[EMNLP Industry 2026](docs/papers.md#p20)</sub>

### 文档、示例与上下文检索

- [DCG-SQL](https://aclanthology.org/2025.acl-long.748/) — 按问题与表列之间的关系检索结构相似的查询示例。 <sub>[ACL 2025](docs/papers.md#p17)</sub>
- [ADEPT-SQL](https://aclanthology.org/2025.acl-demo.27/) — 从术语库和历史查询中找出企业内部的业务规则。 <sub>[ACL System Demonstrations 2025](docs/papers.md#p21)</sub>
- [LinkedIn Text-to-SQL](https://arxiv.org/abs/2507.14372) — 从知识图谱检索表、连接路径和业务术语，修复编译错误。 <sub>[AAE Workshop @ KDD 2025](docs/papers.md#p22)</sub>
- [EntSQL](https://arxiv.org/abs/2606.03363) — 从企业长文档中找出适用的指标定义和报表规则。 <sub>[arXiv 2026](docs/papers.md#p23) · [评测](docs/benchmarks.md#b12)</sub>
- [PASCAL](https://aclanthology.org/2026.emnlp-main.465/) — 按信息缺口和交互成本决定查库、翻文档或追问用户。 <sub>[EMNLP 2026](docs/papers.md#p33)</sub>
- [Cortex Analyst Verified Queries](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository) — 把审核过的问题和 SQL 存入语义模型，追踪后续查询参考了哪个示例。 <sub>[Snowflake](docs/reports.md#i01)</sub>
- [Genie Agent](https://docs.databricks.com/aws/en/genie-agents/best-practices) — 用同义词、指标表达式和回归用例减少选列与计算错误。 <sub>[Databricks](docs/reports.md#i02)</sub>
- [BigQuery Conversational Analytics](https://docs.cloud.google.com/bigquery/docs/conversational-analytics) — 通过预连接视图、术语表和已验证查询统一业务口径。 <sub>[Google Cloud](docs/reports.md#i03)</sub>
- [Select AI](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html) — 通过外键元数据和业务视图减少多表查询中的错误连接。 <sub>[Oracle](docs/reports.md#i08)</sub>
- [DataHub Analytics Agent](https://datahub.com/blog/datahub-analytics-agent/) — 在写 SQL 前检索术语、表负责人和数据新鲜度。 <sub>[DataHub](docs/reports.md#i22)</sub>
- [Open Source Analytics Agents](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/) — 从一个高频问题起步，用参考 SQL 验证业务规则的改动。 <sub>[nao](docs/reports.md#i23)</sub>
- [DataHub Analytics Agent](https://github.com/datahub-project/analytics-agent) — 把对话中确认的指标修订建议写回数据目录。 <sub>[详情](docs/projects.md#o21)</sub>

### 业务指标与语义层

- [Looker Conversational Analytics](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview) — 把业务用语映射到 LookML 维度与度量，遇到歧义时抽样或追问。 <sub>[Google Cloud](docs/reports.md#i04)</sub>
- [Google Data Cloud](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud) — 用目录关联指标公式、底表和连接路径，在不同环境部署智能体。 <sub>[Google Cloud](docs/reports.md#i20)</sub>
- [WrenAI](https://github.com/Canner/WrenAI) — 用 MDL 定义指标与表关系，将逻辑查询转换成目标数据库方言。 <sub>[详情](docs/projects.md#o02)</sub>
- [Cube](https://github.com/cube-js/cube) — 让 BI 工具与智能体共享指标、关联关系和权限规则。 <sub>[详情](docs/projects.md#o12)</sub>
- [Semantic Model Generator](https://github.com/Snowflake-Labs/semantic-model-generator) — 从 Snowflake 表和视图生成语义模型草稿，现已由 Snowsight 原生工具接替。 <sub>[详情](docs/projects.md#o35)</sub>

### 知识图谱与本体

- [Fabric Ontology](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources) — 从业务实体定位底层表，在运行记录中排查映射错误。 <sub>[Microsoft](docs/reports.md#i06)</sub>
- [AIP Analyst](https://www.palantir.com/docs/foundry/aip-analyst/capabilities) — 沿本体关系查找对象，对对象集进行分组和汇总。 <sub>[Palantir](docs/reports.md#i07)</sub>

[查看全部相关资料](docs/topics/understanding.md) · [↑ 返回目录](#top)

<a id="query-generation"></a>

## 查询生成与结构化推理

### 自然语言转 SQL

- [Seq2SQL](https://arxiv.org/abs/1709.00103) — 分别预测聚合、目标列和筛选条件，用执行结果训练条件生成。 <sub>[arXiv 2017](docs/papers.md#p01) · [WikiSQL](docs/benchmarks.md#b01)</sub>
- [PICARD](https://aclanthology.org/2021.emnlp-main.779/) — 逐步解析生成中的 SQL，提前排除语法错误和无效字段。 <sub>[EMNLP 2021](docs/papers.md#p06)</sub>
- [RESDSQL](https://arxiv.org/abs/2302.05965) — 先筛选表列，再生成查询骨架和完整 SQL。 <sub>[AAAI 2023](docs/papers.md#p07)</sub>
- [BIRD](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) — 在大型数据库上同时衡量查询结果是否正确、执行是否高效。 <sub>[NeurIPS 2023](docs/papers.md#p08) · [评测](docs/benchmarks.md#b04)</sub>
- [DAIL-SQL](https://doi.org/10.14778/3641204.3641221) — 按问题相似度和 SQL 结构挑选示例，控制提示长度。 <sub>[PVLDB 2024](docs/papers.md#p10)</sub>
- [QueryGPT](https://www.uber.com/us/en/blog/query-gpt/) — 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 <sub>[Uber](docs/reports.md#i24)</sub>
- [Dataherald](https://github.com/Dataherald/dataherald) — 按问题检索表描述和示例查询，在试运行后修订 SQL。 <sub>[详情](docs/projects.md#o04)</sub>
- [Vanna（原仓库已归档）](https://github.com/vanna-ai/vanna) — 根据用户组控制工具访问，支持查询结果导出和绘图。 <sub>[详情](docs/projects.md#o05)</sub>
- [SQLBot](https://github.com/dataease/SQLBot) — 补全多轮提问中的分析意图，匹配术语、数据表和查询示例。 <sub>[详情](docs/projects.md#o23)</sub>

### 表格推理与问答

- [StructGPT](https://aclanthology.org/2023.emnlp-main.574/) — 按需读取图谱、表格和数据库，逐步收集回答问题所需的证据。 <sub>[EMNLP 2023](docs/papers.md#p09)</sub>
- [TAG](https://arxiv.org/abs/2408.14717) — 把数据库计算和文本理解结合起来，例如先按票房选片，再汇总影评。 <sub>[arXiv 2024](docs/papers.md#p12)</sub>
- [ReAcTable](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf) — 交替执行 SQL 和 Python，从中间表继续筛选和聚合。 <sub>[PVLDB 2024](docs/papers.md#p46)</sub>

### 复杂查询生成

- [Spider](https://aclanthology.org/D18-1425/) — 用训练时未见过的数据库检验多表连接和嵌套查询。 <sub>[EMNLP 2018](docs/papers.md#p02) · [评测](docs/benchmarks.md#b02)</sub>
- [Spider 2.0](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) — 在企业项目环境中查阅文档、处理 SQL 方言并运行多步查询。 <sub>[ICLR 2025](docs/papers.md#p13) · [评测](docs/benchmarks.md#b06)</sub>
- [SGU-SQL](https://proceedings.mlr.press/v267/zhang25k.html) — 对齐问题与库表结构，按 SQL 语法拆解复杂查询。 <sub>[ICML 2025](docs/papers.md#p26)</sub>
- [DevRev NL2SQL](https://arxiv.org/abs/2609.04641) — 处理嵌套字段与多表关联，检查聚合粒度，避免重复计数。 <sub>[arXiv 2026](docs/papers.md#p75) · [评测](docs/benchmarks.md#b20)</sub>

### 查询改写、语义算子与编译

- [QBridge](https://aclanthology.org/2026.acl-long.402/) — 先将用户问题改写成结构化表达，再核查并生成 SQL。 <sub>[ACL 2026](docs/papers.md#p27)</sub>
- [LOTUS](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf) — 用自然语言定义筛选、连接、排序和聚合操作。 <sub>[PVLDB 2025](docs/papers.md#p45)</sub>
- [QUVI](https://arxiv.org/abs/2606.31041) — 将语义层中的指标和维度编译为目标方言的 SQL 片段。 <sub>[arXiv 2026](docs/papers.md#p53)</sub>
- [PARROT](https://arxiv.org/abs/2509.23338) — 检查 SQL 跨方言迁移后能否执行并保持结果一致。 <sub>[arXiv 2025](docs/papers.md#p72) · [评测](docs/benchmarks.md#b23)</sub>
- [MetricFlow](https://github.com/dbt-labs/metricflow) — 根据指标、维度和时间范围规划连接与聚合，生成 SQL。 <sub>[详情](docs/projects.md#o11)</sub>

### 专用模型、训练与数据合成

- [OmniSQL](https://doi.org/10.14778/3749646.3749723) — 从网页表格合成关系数据库、查询和不同风格的问句。 <sub>[PVLDB 2025](docs/papers.md#p38)</sub>
- [OpenSQL](https://doi.org/10.14778/3801059.3801074) — 从问句与 SQL 对合成选列、改写和比较候选的训练样本。 <sub>[PVLDB 2026](docs/papers.md#p39)</sub>
- [STaR-SQL](https://aclanthology.org/2025.acl-long.1187/) — 用正确的推理轨迹训练生成器，再训练验证器筛选结果。 <sub>[ACL 2025](docs/papers.md#p40)</sub>
- [CAPER](https://arxiv.org/abs/2606.03327) — 定位出错的 SQL 子句，为训练和候选排序提供反馈。 <sub>[arXiv 2026](docs/papers.md#p65)</sub>
- [BIRD-RL](https://arxiv.org/abs/2610.29426) — 为每条训练轨迹隔离数据库状态，支持多轮调试写操作。 <sub>[arXiv 2026](docs/papers.md#p67)</sub>
- [MSI-SQL](https://aclanthology.org/2026.findings-emnlp.2390/) — 通过遮蔽并补全表名和连接条件，训练模型比较候选查询。 <sub>[Findings of EMNLP 2026](docs/papers.md#p73)</sub>
- [TSSDA](https://arxiv.org/abs/2611.02132) — 按时间窗口、采样间隔与算子约束生成时序查询。 <sub>[arXiv 2026](docs/papers.md#p81) · [TERN](docs/benchmarks.md#b17)</sub>
- [SQLCoder](https://github.com/defog-ai/sqlcoder) — 将自然语言问题与库表结构转换成 SQL。 <sub>[详情](docs/projects.md#o06)</sub>

### 候选搜索与选择

- [Alpha-SQL](https://proceedings.mlr.press/v267/li25dt.html) — 用树搜索探索候选查询，根据执行结果的一致性选择 SQL。 <sub>[ICML 2025](docs/papers.md#p25)</sub>
- [JudgeSQL](https://aclanthology.org/2026.emnlp-main.1880/) — 按执行结果分组，让评判模型比较每组的代表查询。 <sub>[EMNLP 2026](docs/papers.md#p50)</sub>
- [XiYan-SQL](https://github.com/XGenerationLab/XiYan-SQL) — 从不同路径生成 SQL，用执行反馈修订并选出候选。 <sub>[详情](docs/projects.md#o03)</sub>

[查看全部相关资料](docs/topics/query-generation.md) · [↑ 返回目录](#top)

<a id="agentic-analytics"></a>

## 自主执行与数据分析

### 工具调用与数据库探查

- [SDE-SQL](https://aclanthology.org/2026.acl-long.116/) — 逐个试查筛选条件，定位查询返回空集的原因。 <sub>[ACL 2026](docs/papers.md#p28)</sub>
- [SQL-TRAIL](https://aclanthology.org/2026.acl-long.1677/) — 训练模型借助试探查询和报错修正字段引用。 <sub>[ACL 2026](docs/papers.md#p29)</sub>
- [Holmes-SQL](https://aclanthology.org/2026.emnlp-main.1267/) — 通过多轮 SQL 查证虚构案件，评估证据收集与推理。 <sub>[EMNLP 2026](docs/papers.md#p49)</sub>
- [ReFoRCE](https://arxiv.org/abs/2502.00675) — 先对候选结果投票，平票时再探查字段类型和取值。 <sub>[arXiv 2025](docs/papers.md#p54)</sub>
- [APEX-SQL](https://doi.org/10.1145/3770855.3818075) — 并行试查候选字段，核实取值格式和跨表关联。 <sub>[KDD 2026](docs/papers.md#p76) · [代码](docs/projects.md#o26)</sub>
- [PExA](https://aclanthology.org/2026.acl-short.48/) — 把复杂查询拆成可并行验证的小问题，再合成完整 SQL。 <sub>[ACL 2026](docs/papers.md#p77)</sub>
- [Fabric Data Agent](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) — 限定可查询的数据源，配置 SQL 示例和预设 DAX 查询。 <sub>[Microsoft](docs/reports.md#i05)</sub>
- [LangChain SQLDatabaseToolkit](https://github.com/langchain-ai/langchain) — 提供列出表、查看结构、检查 SQL 和执行查询四种工具。 <sub>[详情](docs/projects.md#o10)</sub>
- [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) — 把数据库连接和参数化查询封装成可复用的工具。 <sub>[详情](docs/projects.md#o25)</sub>

### 规划、工作流与多智能体

- [MARS-SQL](https://proceedings.mlr.press/v306/yang26dh.html) — 让不同智能体分担表列选择、交互式生成和候选验证。 <sub>[ICML 2026](docs/papers.md#p31) · [代码](docs/projects.md#o16)</sub>
- [SquRL](https://proceedings.mlr.press/v306/wang26eg.html) — 根据问题难度选择查询流程，兼顾正确率和耗时。 <sub>[ICML 2026](docs/papers.md#p32)</sub>
- [MAC-SQL](https://aclanthology.org/2025.coling-main.36/) — 分工完成表列筛选、子查询生成和执行纠错。 <sub>[COLING 2025](docs/papers.md#p56)</sub>
- [Rethinking Decomposition](https://arxiv.org/abs/2611.38183) — 在相同验证条件下比较直接生成与分步求解的准确率和延迟。 <sub>[arXiv 2026](docs/papers.md#p64)</sub>
- [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) — 根据谁决定下一步，区分固定工作流和自主智能体。 <sub>[Anthropic](docs/reports.md#i26)</sub>
- [SquRL](https://github.com/Satissss/SquRL) — 训练小模型按问题选择解析、生成和优化组件。 <sub>[详情](docs/projects.md#o27)</sub>

### 交互与需求澄清

- [CoSQL](https://aclanthology.org/D19-1204/) — 通过多轮对话确认本轮查询该沿用哪些历史条件。 <sub>[EMNLP-IJCNLP 2019](docs/papers.md#p03) · [评测](docs/benchmarks.md#b03)</sub>
- [BIRD-INTERACT](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) — 通过模拟用户测试智能体能否问清需求并修复失败的数据库操作。 <sub>[ICLR 2026](docs/papers.md#p14) · [评测](docs/benchmarks.md#b07)</sub>
- [MTSQL-R1](https://aclanthology.org/2026.acl-long.1563/) — 核对多轮对话中的实体与历史条件，防止遗漏用户先前的限制。 <sub>[ACL 2026](docs/papers.md#p30)</sub>
- [ABISS](https://arxiv.org/abs/2607.23340) — 当问题有歧义或缺少数据时，评估系统能否问到关键条件。 <sub>[arXiv 2026](docs/papers.md#p82) · [评测](docs/benchmarks.md#b16)</sub>
- [BIRD-INTERACT](https://github.com/bird-bench/BIRD-Interact) — 提供对话和自主探索两种模式，可在关联任务间保留数据库改动。 <sub>[详情](docs/projects.md#o14)</sub>

### 经验记忆、技能与持续学习

- [MERIT](https://aclanthology.org/2026.emnlp-main.1986/) — 在任务开始时检索历史策略，每轮操作前再查相似步骤。 <sub>[EMNLP 2026](docs/papers.md#p41) · [代码](docs/projects.md#o29)</sub>
- [AgentSM](https://arxiv.org/abs/2601.15709) — 复用同一数据库上的历史操作，减少重复查表和试查。 <sub>[arXiv 2026](docs/papers.md#p42)</sub>
- [FDABench2](https://arxiv.org/abs/2612.16865) — 测试智能体能否复用经验，并在业务规则变更后更新判断。 <sub>[arXiv 2026](docs/papers.md#p58) · [评测](docs/benchmarks.md#b13)</sub>

### 数据分析、可视化与 BI

- [InfiAgent-DABench](https://proceedings.mlr.press/v235/hu24s.html) — 让智能体运行 Python 分析 CSV，按参考答案核对结果。 <sub>[ICML 2024](docs/papers.md#p11) · [评测](docs/benchmarks.md#b05)</sub>
- [DataLab](https://doi.org/10.1109/ICDE65448.2025.00326) — 在同一本可编辑笔记本中完成取数、分析和制图。 <sub>[ICDE 2025](docs/papers.md#p51)</sub>
- [Analytic Agent](https://arxiv.org/abs/2605.21027) — 通过已有分析 API 查询指标，沿用企业的访问权限。 <sub>[arXiv 2026](docs/papers.md#p52)</sub>
- [QwenPaw-Data](https://arxiv.org/abs/2607.11019) — 串联指标检索、异常检测和下钻分析，保留结论对应的数据来源。 <sub>[arXiv 2026](docs/papers.md#p74)</sub>
- [Argo-Bench](https://arxiv.org/abs/2610.02122) — 根据指定时点前的经营数据做预测和预算决策。 <sub>[arXiv 2026](docs/papers.md#p80) · [评测](docs/benchmarks.md#b18)</sub>
- [OpenAI Data Agent](https://openai.com/index/inside-our-in-house-data-agent/) — 追溯建表代码，区分字段相似、统计范围不同的数据表。 <sub>[OpenAI](docs/reports.md#i11)</sub>
- [Claude Tag](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions) — 在 Slack 中复用团队分析方法，结合故障记录解释指标波动。 <sub>[Anthropic](docs/reports.md#i12)</sub>
- [Vera](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/) — 由业务负责人审核测试题，检查智能体能否选对表和指标定义。 <sub>[DoorDash 2026-09-16](docs/reports.md#i15)</sub>
- [ChatGPT Work](https://openai.com/index/put-data-to-work/) — 从指标追问生成团队可编辑、可刷新的分析看板。 <sub>[OpenAI](docs/reports.md#i21)</sub>
- [DB-GPT](https://github.com/eosphoros-ai/DB-GPT) — 将版本化的指标定义与可复用的分析流程结合，保留查询和结果表。 <sub>[详情](docs/projects.md#o01)</sub>
- [PandasAI](https://github.com/Sinaptik-AI/pandas-ai) — 用自然语言查询数据框，借助 DuckDB 和 Python 生成图表。 <sub>[详情](docs/projects.md#o07)</sub>
- [Datus Agent](https://github.com/Datus-ai/Datus-agent) — 从指标库匹配业务问题，缺少适用指标时说明原因。 <sub>[详情](docs/projects.md#o19)</sub>
- [nao](https://github.com/getnao/nao) — 联查数仓与本地文件，生成可分享的交互式报表。 <sub>[详情](docs/projects.md#o20)</sub>
- [Lightdash](https://github.com/lightdash/lightdash) — 让仪表盘和分析智能体共用 dbt 或 YAML 中的指标定义。 <sub>[详情](docs/projects.md#o24)</sub>
- [Data Formulator](https://github.com/microsoft/data-formulator) — 在同一分析步骤上尝试不同的数据转换，并排比较图表。 <sub>[详情](docs/projects.md#o34)</sub>
- [DABstep](https://huggingface.co/blog/dabstep) — 结合支付记录、费率规则和手册，计算手续费与欺诈率。 <sub>[详情](docs/benchmarks.md#b25)</sub>

### 多源分析

- [Data Agent Benchmark](https://aclanthology.org/2026.emnlp-main.1872/) — 跨数据库匹配格式不同的关联键，合并结构化记录和文本证据。 <sub>[EMNLP 2026](docs/papers.md#p15) · [代码](docs/projects.md#o30) · [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08)</sub>
- [UniDataBench](https://aclanthology.org/2026.acl-long.1556/) — 测试智能体能否跨来源发现趋势并写出分析摘要。 <sub>[ACL 2026](docs/papers.md#p78) · [评测](docs/benchmarks.md#b21)</sub>
- [DataSpace](https://arxiv.org/abs/2608.03451) — 从数据库、文档、文件和视频中取证，提交完整的 CSV 结果表。 <sub>[arXiv 2026](docs/papers.md#p79) · [代码](docs/projects.md#o31) · [评测](docs/benchmarks.md#b19)</sub>
- [MindsHub](https://github.com/mindsdb/mindshub) — 将计算下推到各数据源，在本地合并跨库结果。 <sub>[详情](docs/projects.md#o08)</sub>
- [DataFoundry](https://github.com/datagallery-ai/DataAgent) — 从检查点分支，针对结果表中的选定行列继续追问。 <sub>[详情](docs/projects.md#o18)</sub>

### 数据科学与建模

- [DA-Code](https://aclanthology.org/2024.emnlp-main.748/) — 在可执行项目环境中检查数据整理、图表和机器学习结果。 <sub>[EMNLP 2024](docs/papers.md#p85) · [评测](docs/benchmarks.md#b24)</sub>
- [DSAgentBench](https://aclanthology.org/2026.emnlp-main.107/) — 让智能体操作桌面软件完成取数、建模和可视化。 <sub>[EMNLP 2026](docs/papers.md#p86) · [评测](docs/benchmarks.md#b26)</sub>
- [Data Agent Kit](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit) — 将支付欺诈分析从一次性笔记本转成每日运行的复核流程。 <sub>[Google Cloud](docs/reports.md#i17)</sub>
- [DeepAnalyze](https://github.com/ruc-datalab/DeepAnalyze) — 对多个 CSV 和 Excel 文件执行数据准备、建模和可视化。 <sub>[详情](docs/projects.md#o22)</sub>

[查看全部相关资料](docs/topics/agentic-analytics.md) · [↑ 返回目录](#top)

<a id="reliability"></a>

## 可信性与评测

### 查询与证据验证

- [PV-SQL](https://aclanthology.org/2026.findings-acl.1286/) — 对照用户要求逐项检查 SQL，找出能运行却漏掉的条件。 <sub>[Findings of ACL 2026](docs/papers.md#p34)</sub>
- [GBV-SQL](https://aclanthology.org/2026.acl-long.837/) — 把生成的 SQL 译回自然语言，检查是否偏离原意。 <sub>[ACL 2026](docs/papers.md#p35)</sub>
- [ByteDance Data Agent](https://arxiv.org/abs/2612.10222) — 按证据、计划和结果检查大数据作业诊断与分析查询。 <sub>[arXiv 2026](docs/papers.md#p59)</sub>

### 不确定性与拒答

- [RTS](https://doi.org/10.1145/3709719) — 识别模型拿不准的表和列，决定何时请用户确认。 <sub>[PACMMOD (SIGMOD) 2025](docs/papers.md#p36)</sub>
- [FINCH 2.0](https://arxiv.org/abs/2612.14463) — 在多轮金融问答中判断何时写 SQL、追问或拒答。 <sub>[arXiv 2026](docs/papers.md#p60) · [评测](docs/benchmarks.md#b14)</sub>
- [SQLConsensus](https://arxiv.org/abs/2612.05176) — 结合执行结果和子句结构的一致性，筛出需要人工复查的查询。 <sub>[arXiv 2026](docs/papers.md#p62)</sub>
- [RefGRPO](https://arxiv.org/abs/2606.14211) — 奖励能正确判断自身答案对错的智能体。 <sub>[arXiv 2026](docs/papers.md#p68)</sub>

### 错误诊断与修复

- [DiagSQL](https://neurips.cc/virtual/2026/poster/155455) — 输出错误类型和原因，帮助生成模型修订语义有误的 SQL。 <sub>[NeurIPS 2026](docs/papers.md#p66) · [代码](docs/projects.md#o36)</sub>
- [SQLens](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html) — 利用查询计划和元数据排查能执行却答非所问的 SQL。 <sub>[NeurIPS 2025](docs/papers.md#p70)</sub>
- [SWE-SQL](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) — 根据真实故障描述修复查询，用测试用例核对修订结果。 <sub>[NeurIPS 2025](docs/papers.md#p71) · [BIRD-CRITIC](docs/benchmarks.md#b22)</sub>

### 权限与业务规则

- [Warehouse Data Access](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/) — 根据访问目的和数据所有方的规则决定是否允许预览。 <sub>[Meta](docs/reports.md#i25)</sub>

### 评测协议、指标与运行监测

- [ROSE](https://aclanthology.org/2026.acl-long.257/) — 结合用户意图复核执行结果，识别歧义和参考查询错误。 <sub>[ACL 2026](docs/papers.md#p37)</sub>
- [GEX](https://arxiv.org/abs/2612.11688) — 通过表名和标识符重映射，检验答对的查询是否依赖隐藏信息。 <sub>[arXiv 2026](docs/papers.md#p61)</sub>
- [SQL Tool Ablation](https://arxiv.org/abs/2611.41327) — 分开衡量语义层工具提供字段信息和翻译 SQL 的作用。 <sub>[arXiv 2026](docs/papers.md#p63)</sub>
- [CAREFUL](https://neurips.cc/virtual/2026/poster/139633) — 检验查询是否同时满足权限、并发、业务规则和资源限制。 <sub>[NeurIPS 2026](docs/papers.md#p69) · [评测](docs/benchmarks.md#b15)</sub>
- [Cortex Analyst Evaluations](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations) — 评测前移除待测试的示例，修改语义视图后复测同一批问题。 <sub>[Snowflake](docs/reports.md#i09)</sub>
- [Agentic Analytics Benchmark](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist) — 在合成数仓中比较查询质量、交互轮数、延迟和费用。 <sub>[ClickHouse](docs/reports.md#i16)</sub>
- [BigQuery & Looker](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker) — 分开监测运行性能和审计对话，按预计扫描量限制查询。 <sub>[Google Cloud](docs/reports.md#i18)</sub>
- [Data Agent Simulation](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents) — 模拟口径冲突与重复数据，检查测试题能否识别常见错误。 <sub>[Google Cloud](docs/reports.md#i19)</sub>
- [Data Agent MNIST](https://github.com/ClickHouse/data-agent-mnist) — 在自有数仓快照上比较智能体回答，用多个模型交叉评分。 <sub>[详情](docs/projects.md#o32)</sub>

[查看全部相关资料](docs/topics/reliability.md) · [↑ 返回目录](#top)

<a id="preparation"></a>

## 数据准备

- [DocETL](https://doi.org/10.14778/3746405.3746426) — 在样本文档上比较拆分、分块和汇总策略，再处理完整文档集。 <sub>[PVLDB 2025](docs/papers.md#p43) · [代码](docs/projects.md#o13)</sub>
- [AutoPrep](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf) — 根据目标问题派生字段、统一格式，生成可直接分析的表。 <sub>[PVLDB 2025](docs/papers.md#p44)</sub>
- [Data Agent Kit](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) — 生成 dbt 转换、BigQuery 查询和可逐步检查的建模笔记本。 <sub>[详情](docs/projects.md#o33)</sub>

[查看全部相关资料](docs/topics/preparation.md) · [↑ 返回目录](#top)

<a id="management"></a>

## 数据管理

- [D-Bot](https://doi.org/10.14778/3675034.3675043) — 结合告警、运行指标和日志定位数据库故障。 <sub>[PVLDB 2024](docs/papers.md#p57)</sub>

[查看全部相关资料](docs/topics/management.md) · [↑ 返回目录](#top)

<a id="guides"></a>

## 综述与教程

- [Text-to-SQL Survey](https://doi.org/10.1145/3737873) — 从提示设计和模型微调两条路线梳理自然语言查询方法。 <sub>[ACM Computing Surveys 2025](docs/papers.md#p47)</sub>
- [Reasoning and Efficiency in Text-to-SQL](https://www.mdpi.com/2079-9292/15/21/5003) — 比较查询推理方法及其训练、搜索和验证成本。 <sub>[Electronics 2026](docs/papers.md#p48)</sub>
- [A Survey of Data Agents](https://arxiv.org/abs/2510.23587) — 从人和智能体各自承担的决策与执行责任，理解六级自主性。 <sub>[arXiv 2026](docs/papers.md#p83)</sub>
- [Data Agents: Levels, State of the Art, and Open Problems](https://arxiv.org/abs/2602.04261) — 用数据库诊断、数据准备和分析案例解释从辅助到自主的变化。 <sub>[SIGMOD 2026](docs/papers.md#p84)</sub>
- [Awesome Data Agent Papers](https://github.com/SJTU-DMTai/Awesome-Data-Agent-Papers) — 按研究领域收集数据智能体论文，并列出论文与代码链接。 <sub>[详情](docs/resources.md#w06)</sub>
- [Analytics Agent Articles](https://github.com/GetCassis/analytics-agent-articles) — 按团队和工程问题查找企业分析智能体的实践文章。 <sub>[详情](docs/resources.md#w09)</sub>
- [The Data Engineering Handbook](https://github.com/DataExpert-io/data-engineer-handbook) — 从入门路线图和实战项目了解数据工程工具与工作流程。 <sub>[详情](docs/resources.md#w15)</sub>
- [Awesome Text2SQL](https://github.com/eosphoros-ai/Awesome-Text2SQL) — 按模型路线查找自然语言转 SQL 的教程和论文。 <sub>[详情](docs/resources.md#w16)</sub>
- [Awesome-LLM-based-Text2SQL](https://github.com/DEEP-PolyU/Awesome-LLM-based-Text2SQL) — 按上下文学习与微调方法检索论文、数据集和项目。 <sub>[详情](docs/resources.md#w17)</sub>
- [Awesome Data Agents](https://github.com/HKUSTDial/awesome-data-agents) — 按自主等级与任务查找论文、系统案例和 SIGMOD 教程。 <sub>[详情](docs/resources.md#w18)</sub>

### 论文检索与扩展阅读

[中国计算机学会推荐国际学术会议和期刊目录](docs/resources.md#w01) · [ACL Anthology](docs/resources.md#w02) · [Proceedings of the VLDB Endowment (PVLDB)](docs/resources.md#w03) · [Proceedings of Machine Learning Research (PMLR)](docs/resources.md#w04) · [dblp: computer science bibliography](docs/resources.md#w05) · [arXiv](docs/resources.md#w07) · [ACM Digital Library](docs/resources.md#w08) · [NeurIPS 2026 · Downloads](docs/resources.md#w10) · [OpenReview](docs/resources.md#w11) · [Awesome Finance Agents](docs/resources.md#w12) · [Awesome AI Agents](docs/resources.md#w13) · [Awesome List of AI Agents](docs/resources.md#w14)

[↑ 返回目录](#top) · [English](README.md) · [参与维护](CONTRIBUTING.md)
