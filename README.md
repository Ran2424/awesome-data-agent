<h1 align="center">Awesome Data Agent</h1>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">Curated papers, open-source projects, benchmarks and industry case studies on data agents.</p>

Data agents break complex tasks into steps, run SQL or Python with tools, and adjust their plans based on the results. These tasks range from data management and preparation to querying and analysis.

<a id="top"></a>

### Getting Started

Start with [surveys and tutorials](#guides) or explore [case studies from Uber and DoorDash](docs/systems.md).

---

### Research Topics

01　**[Data Understanding & Grounding](#understanding)**<br>
　　Data discovery · Schema linking · Context engineering · Semantic layers

02　**[Query Generation & Reasoning](#query-generation)**<br>
　　Text-to-SQL · Table reasoning and QA · Query rewriting and compilation

03　**[Agentic Execution & Analytics](#agentic-analytics)**<br>
　　Task planning · Tool use · Multi-source analysis · Visualization

04　**[Reliability & Evaluation](#reliability)**<br>
　　Result verification · Error diagnosis · Access control · Benchmarks

### Related Areas

[Data Preparation](#preparation) · [Data Management](#management)

<a id="library"></a>

### Resource Library

One task can span several topics. Querying covers table selection, SQL generation and verification.

**By type**　[Papers](docs/papers.md) · [Reports & Docs](docs/reports.md) · [Open Source](docs/projects.md) · [Datasets & Benchmarks](docs/benchmarks.md) · [Learning & Search](docs/resources.md)

**By task**　[Management](docs/tasks/management.md) · [Preparation](docs/tasks/preparation.md) · [Querying](docs/tasks/querying.md) · [Analysis](docs/tasks/analysis.md)

<a id="understanding"></a>

## Data Understanding & Grounding

### Finding data

- [LlamaIndex](https://github.com/run-llama/llama_index) — Finds relevant tables and uses entities from SQL results to search documents. <sub>[Details](docs/projects.md#o09)</sub>

### Matching tables and columns

- [Schema GNN](https://aclanthology.org/P19-1448/) — Uses foreign keys and earlier column choices to find missing join tables. <sub>[ACL 2019](docs/papers.md#p04)</sub>
- [RAT-SQL](https://aclanthology.org/2020.acl-main.677/) — Links question words to columns and values while encoding key relationships. <sub>[ACL 2020](docs/papers.md#p05)</sub>
- [LinkAlign](https://aclanthology.org/2025.emnlp-main.51/) — Rewrites a question using retrieval feedback to find the right database, tables and columns. <sub>[EMNLP 2025](docs/papers.md#p16) · [Code](docs/projects.md#o15)</sub>
- [DSR-SQL](https://aclanthology.org/2026.emnlp-main.1688/) — Compares SQL generated from filtered and full schemas to recover tables lost during pruning. <sub>[EMNLP 2026](docs/papers.md#p18)</sub>
- [DRAG](https://aclanthology.org/2026.findings-emnlp.1971/) — Separates schema retrieval from business knowledge retrieval in enterprise variants of Spider and BIRD. <sub>[Findings of EMNLP 2026](docs/papers.md#p24) · [BIRD-Ent](docs/benchmarks.md#b09) · [Spider-Ent](docs/benchmarks.md#b10)</sub>
- [CHESS](https://arxiv.org/abs/2405.16755) — Retrieves column descriptions and cell values to narrow large schemas before writing SQL. <sub>[arXiv 2024](docs/papers.md#p55)</sub>

### Matching stored values

- [VLD-Bench](https://doi.org/10.1145/3802029) — Tests whether models can match user expressions to stored values across 18 kinds of variation. <sub>[PACMMOD (SIGMOD) 2026](docs/papers.md#p19) · [Benchmark](docs/benchmarks.md#b11)</sub>
- [FLINT](https://aclanthology.org/2026.emnlp-industry.42/) — Maps currencies, financial metrics and reporting periods to keys in reference tables. <sub>[EMNLP Industry 2026](docs/papers.md#p20)</sub>

### Retrieving rules and examples

- [DCG-SQL](https://aclanthology.org/2025.acl-long.748/) — Retrieves examples whose questions connect to tables and columns in similar ways. <sub>[ACL 2025](docs/papers.md#p17)</sub>
- [ADEPT-SQL](https://aclanthology.org/2025.acl-demo.27/) — Uses a glossary and prior queries to recover business rules behind unfamiliar column names. <sub>[ACL System Demonstrations 2025](docs/papers.md#p21)</sub>
- [LinkedIn Text-to-SQL](https://arxiv.org/abs/2507.14372) — Retrieves join paths and business terms from a knowledge graph and repairs compilation errors. <sub>[AAE Workshop @ KDD 2025](docs/papers.md#p22)</sub>
- [EntSQL](https://arxiv.org/abs/2606.03363) — Tests whether models can find the right reporting rules in long business documents. <sub>[arXiv 2026](docs/papers.md#p23) · [Benchmark](docs/benchmarks.md#b12)</sub>
- [PASCAL](https://aclanthology.org/2026.emnlp-main.465/) — Weighs the cost of inspecting tables, reading documents and asking for clarification. <sub>[EMNLP 2026](docs/papers.md#p33)</sub>
- [Cortex Analyst Verified Queries](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository) — Stores reviewed question–SQL pairs and identifies which example informed a new answer. <sub>[Snowflake](docs/reports.md#i01)</sub>
- [Genie Agent](https://docs.databricks.com/aws/en/genie-agents/best-practices) — Configures synonyms, metric expressions and regression cases for recurring business questions. <sub>[Databricks](docs/reports.md#i02)</sub>
- [BigQuery Conversational Analytics](https://docs.cloud.google.com/bigquery/docs/conversational-analytics) — Combines prejoined views, glossaries and verified queries to keep metric definitions consistent. <sub>[Google Cloud](docs/reports.md#i03)</sub>
- [Select AI](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html) — Exposes key metadata and encodes recurring joins and formulas in database views. <sub>[Oracle](docs/reports.md#i08)</sub>
- [DataHub Analytics Agent](https://datahub.com/blog/datahub-analytics-agent/) — Checks business definitions, ownership and data freshness before generating SQL. <sub>[DataHub](docs/reports.md#i22)</sub>
- [Open Source Analytics Agents](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/) — Starts with one frequent question and tests rule changes against reference SQL. <sub>[nao](docs/reports.md#i23)</sub>
- [DataHub Analytics Agent](https://github.com/datahub-project/analytics-agent) — Proposes catalog updates from corrections made during an analytics conversation. <sub>[Details](docs/projects.md#o21)</sub>

### Defining business metrics

- [Looker Conversational Analytics](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview) — Maps business terms to LookML dimensions and measures and clarifies ambiguous values. <sub>[Google Cloud](docs/reports.md#i04)</sub>
- [Google Data Cloud](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud) — Connects metrics to source tables and join paths and tracks agent configurations across environments. <sub>[Google Cloud](docs/reports.md#i20)</sub>
- [WrenAI](https://github.com/Canner/WrenAI) — Defines metrics and relationships in MDL and compiles logical SQL for the target database. <sub>[Details](docs/projects.md#o02)</sub>
- [Cube](https://github.com/cube-js/cube) — Shares metrics, joins and access rules across BI tools and agents. <sub>[Details](docs/projects.md#o12)</sub>
- [Semantic Model Generator](https://github.com/Snowflake-Labs/semantic-model-generator) — Drafts semantic models from Snowflake tables and views, a task now handled by Snowsight. <sub>[Details](docs/projects.md#o35)</sub>

### Connecting business entities

- [Fabric Ontology](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources) — Resolves business entities to data sources and traces incorrect mappings through run history. <sub>[Microsoft](docs/reports.md#i06)</sub>
- [AIP Analyst](https://www.palantir.com/docs/foundry/aip-analyst/capabilities) — Follows relationships between business objects and aggregates the resulting sets. <sub>[Palantir](docs/reports.md#i07)</sub>

[Full topic index](docs/topics/understanding.md) · [↑ Back to contents](#top)

<a id="query-generation"></a>

## Query Generation & Reasoning

### Text-to-SQL

- [Seq2SQL](https://arxiv.org/abs/1709.00103) — Learns SQL filters from execution results so equivalent conditions can appear in any order. <sub>[arXiv 2017](docs/papers.md#p01) · [WikiSQL](docs/benchmarks.md#b01)</sub>
- [PICARD](https://aclanthology.org/2021.emnlp-main.779/) — Rejects invalid SQL tokens during generation by parsing each partial query. <sub>[EMNLP 2021](docs/papers.md#p06)</sub>
- [RESDSQL](https://arxiv.org/abs/2302.05965) — Ranks schema elements and drafts a query skeleton before filling in SQL. <sub>[AAAI 2023](docs/papers.md#p07)</sub>
- [BIRD](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) — Measures accuracy and runtime on large databases with messy values and domain-specific rules. <sub>[NeurIPS 2023](docs/papers.md#p08) · [Benchmark](docs/benchmarks.md#b04)</sub>
- [DAIL-SQL](https://doi.org/10.14778/3641204.3641221) — Chooses examples by question similarity and SQL structure to keep prompts short. <sub>[PVLDB 2024](docs/papers.md#p10)</sub>
- [QueryGPT](https://www.uber.com/us/en/blog/query-gpt/) — Narrows retrieval by business intent and asks users to confirm tables before writing SQL. <sub>[Uber](docs/reports.md#i24)</sub>
- [Dataherald](https://github.com/Dataherald/dataherald) — Retrieves table descriptions and sample queries, then revises SQL after trial runs. <sub>[Details](docs/projects.md#o04)</sub>
- [Vanna (archived)](https://github.com/vanna-ai/vanna) — Checks tool access by user group and exposes result previews and CSV files for plotting. <sub>[Details](docs/projects.md#o05)</sub>
- [SQLBot](https://github.com/dataease/SQLBot) — Resolves follow-up questions and matches business terms to tables and example queries. <sub>[Details](docs/projects.md#o23)</sub>

### Answering questions over tables

- [StructGPT](https://aclanthology.org/2023.emnlp-main.574/) — Reads selected parts of graphs, tables or databases to decide what evidence to fetch next. <sub>[EMNLP 2023](docs/papers.md#p09)</sub>
- [TAG](https://arxiv.org/abs/2408.14717) — Combines database operations with language reasoning to answer questions over text and structured fields. <sub>[arXiv 2024](docs/papers.md#p12)</sub>
- [ReAcTable](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf) — Switches between SQL and Python as each intermediate table reveals the next step. <sub>[PVLDB 2024](docs/papers.md#p46)</sub>

### Complex queries

- [Spider](https://aclanthology.org/D18-1425/) — Tests joins and nested queries on databases held out from training. <sub>[EMNLP 2018](docs/papers.md#p02) · [Benchmark](docs/benchmarks.md#b02)</sub>
- [Spider 2.0](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) — Tests enterprise SQL workflows that require project code, dialect documentation and repeated queries. <sub>[ICLR 2025](docs/papers.md#p13) · [Benchmark](docs/benchmarks.md#b06)</sub>
- [SGU-SQL](https://proceedings.mlr.press/v267/zhang25k.html) — Aligns question and schema graphs to break complex SQL into smaller tasks. <sub>[ICML 2025](docs/papers.md#p26)</sub>
- [DevRev NL2SQL](https://arxiv.org/abs/2609.04641) — Checks nested fields, join paths and aggregation grain before running enterprise queries. <sub>[arXiv 2026](docs/papers.md#p75) · [Benchmark](docs/benchmarks.md#b20)</sub>

### Rewriting and compiling queries

- [QBridge](https://aclanthology.org/2026.acl-long.402/) — Checks a structured rewrite of the request before generating and revising SQL. <sub>[ACL 2026](docs/papers.md#p27)</sub>
- [LOTUS](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf) — Lets developers express filters, joins, ranking and aggregation in natural language. <sub>[PVLDB 2025](docs/papers.md#p45)</sub>
- [QUVI](https://arxiv.org/abs/2606.31041) — Compiles shared metrics and dimensions into SQL fragments for different database dialects. <sub>[arXiv 2026](docs/papers.md#p53)</sub>
- [PARROT](https://arxiv.org/abs/2509.23338) — Checks that translated SQL runs on the target system and preserves results. <sub>[arXiv 2025](docs/papers.md#p72) · [Benchmark](docs/benchmarks.md#b23)</sub>
- [MetricFlow](https://github.com/dbt-labs/metricflow) — Plans joins and aggregations from requested metrics, dimensions and date ranges. <sub>[Details](docs/projects.md#o11)</sub>

### Training models and generating data

- [OmniSQL](https://doi.org/10.14778/3749646.3749723) — Builds relational databases and varied training questions from web tables. <sub>[PVLDB 2025](docs/papers.md#p38)</sub>
- [OpenSQL](https://doi.org/10.14778/3801059.3801074) — Derives schema selection and query comparison examples from question–SQL pairs. <sub>[PVLDB 2026](docs/papers.md#p39)</sub>
- [STaR-SQL](https://aclanthology.org/2025.acl-long.1187/) — Trains a generator on successful reasoning traces and a verifier on both successes and failures. <sub>[ACL 2025](docs/papers.md#p40)</sub>
- [CAPER](https://arxiv.org/abs/2606.03327) — Learns to flag faulty SQL clauses and score intermediate generation steps. <sub>[arXiv 2026](docs/papers.md#p65)</sub>
- [BIRD-RL](https://arxiv.org/abs/2610.29426) — Isolates database state per training run so agents can debug changes across turns. <sub>[arXiv 2026](docs/papers.md#p67)</sub>
- [MSI-SQL](https://aclanthology.org/2026.findings-emnlp.2390/) — Trains on masked table names and joins, then compares completions across candidates. <sub>[Findings of EMNLP 2026](docs/papers.md#p73)</sub>
- [TSSDA](https://arxiv.org/abs/2611.02132) — Generates time-series questions and SQL under sampling and window constraints. <sub>[arXiv 2026](docs/papers.md#p81) · [TERN](docs/benchmarks.md#b17)</sub>
- [SQLCoder](https://github.com/defog-ai/sqlcoder) — Generates SQL from a question and database schema using Defog’s specialized models. <sub>[Details](docs/projects.md#o06)</sub>

### Choosing a query

- [Alpha-SQL](https://proceedings.mlr.press/v267/li25dt.html) — Searches alternative query paths and uses agreement among execution results to guide selection. <sub>[ICML 2025](docs/papers.md#p25)</sub>
- [JudgeSQL](https://aclanthology.org/2026.emnlp-main.1880/) — Ranks groups of equivalent results by comparing representative queries in pairs. <sub>[EMNLP 2026](docs/papers.md#p50)</sub>
- [XiYan-SQL](https://github.com/XGenerationLab/XiYan-SQL) — Generates SQL through multiple paths and ranks candidates after execution-based repairs. <sub>[Details](docs/projects.md#o03)</sub>

[Full topic index](docs/topics/query-generation.md) · [↑ Back to contents](#top)

<a id="agentic-analytics"></a>

## Agentic Execution & Analytics

### Exploring databases with tools

- [SDE-SQL](https://aclanthology.org/2026.acl-long.116/) — Tests predicates separately to find out why a query returns no rows. <sub>[ACL 2026](docs/papers.md#p28)</sub>
- [SQL-TRAIL](https://aclanthology.org/2026.acl-long.1677/) — Trains models to probe stored values and resolve ambiguous column references. <sub>[ACL 2026](docs/papers.md#p29)</sub>
- [Holmes-SQL](https://aclanthology.org/2026.emnlp-main.1267/) — Uses fictional investigations to test how agents collect and weigh evidence across queries. <sub>[EMNLP 2026](docs/papers.md#p49)</sub>
- [ReFoRCE](https://arxiv.org/abs/2502.00675) — Probes column types and values when parallel SQL attempts tie in a vote. <sub>[arXiv 2025](docs/papers.md#p54)</sub>
- [APEX-SQL](https://doi.org/10.1145/3770855.3818075) — Probes candidate columns in parallel to verify stored formats and join relationships. <sub>[KDD 2026](docs/papers.md#p76) · [Code](docs/projects.md#o26)</sub>
- [PExA](https://aclanthology.org/2026.acl-short.48/) — Runs independent SQL probes in parallel before assembling the final query. <sub>[ACL 2026](docs/papers.md#p77)</sub>
- [Fabric Data Agent](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) — Scopes data sources and routes questions to SQL examples or predefined DAX queries. <sub>[Microsoft](docs/reports.md#i05)</sub>
- [LangChain SQLDatabaseToolkit](https://github.com/langchain-ai/langchain) — Provides tools to list tables, inspect schemas, check SQL and run queries. <sub>[Details](docs/projects.md#o10)</sub>
- [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) — Exposes shared database connections and parameterized queries as tools for agents. <sub>[Details](docs/projects.md#o25)</sub>

### Planning and coordinating agents

- [MARS-SQL](https://proceedings.mlr.press/v306/yang26dh.html) — Uses separate agents to select schema elements, interact with the database and verify query histories. <sub>[ICML 2026](docs/papers.md#p31) · [Code](docs/projects.md#o16)</sub>
- [SquRL](https://proceedings.mlr.press/v306/wang26eg.html) — Learns which SQL workflow fits a question under accuracy and latency constraints. <sub>[ICML 2026](docs/papers.md#p32)</sub>
- [MAC-SQL](https://aclanthology.org/2025.coling-main.36/) — Splits complex questions into subqueries and revises the assembled SQL using SQLite feedback. <sub>[COLING 2025](docs/papers.md#p56)</sub>
- [Rethinking Decomposition](https://arxiv.org/abs/2611.38183) — Compares direct generation and decomposition under the same schema and validation conditions. <sub>[arXiv 2026](docs/papers.md#p64)</sub>
- [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) — Explains when to let an agent choose the next step and when to use a fixed workflow. <sub>[Anthropic](docs/reports.md#i26)</sub>
- [SquRL](https://github.com/Satissss/SquRL) — Trains a small model to assemble SQL workflows from parsing, generation and optimization components. <sub>[Details](docs/projects.md#o27)</sub>

### Clarifying requests

- [CoSQL](https://aclanthology.org/D19-1204/) — Tracks which filters a user wants to keep as a conversation evolves. <sub>[EMNLP-IJCNLP 2019](docs/papers.md#p03) · [Benchmark](docs/benchmarks.md#b03)</sub>
- [BIRD-INTERACT](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) — Tests how agents clarify requests and recover from failed database operations with a simulated user. <sub>[ICLR 2026](docs/papers.md#p14) · [Benchmark](docs/benchmarks.md#b07)</sub>
- [MTSQL-R1](https://aclanthology.org/2026.acl-long.1563/) — Checks candidate results against entities and constraints from previous turns. <sub>[ACL 2026](docs/papers.md#p30)</sub>
- [ABISS](https://arxiv.org/abs/2607.23340) — Tests whether agents ask useful follow-ups or explain why the data cannot answer a request. <sub>[arXiv 2026](docs/papers.md#p82) · [Benchmark](docs/benchmarks.md#b16)</sub>
- [BIRD-INTERACT](https://github.com/bird-bench/BIRD-Interact) — Supports scripted dialogue and autonomous exploration with persistent database changes. <sub>[Details](docs/projects.md#o14)</sub>

### Reusing past experience

- [MERIT](https://aclanthology.org/2026.emnlp-main.1986/) — Retrieves a strategy at the start of a task and relevant tool actions at each turn. <sub>[EMNLP 2026](docs/papers.md#p41) · [Code](docs/projects.md#o29)</sub>
- [AgentSM](https://arxiv.org/abs/2601.15709) — Reuses exploration and verification steps from earlier questions on the same database. <sub>[arXiv 2026](docs/papers.md#p42)</sub>
- [FDABench2](https://arxiv.org/abs/2612.16865) — Tests whether agents reuse experience and adapt when business definitions change. <sub>[arXiv 2026](docs/papers.md#p58) · [Benchmark](docs/benchmarks.md#b13)</sub>

### Business analysis and visualization

- [InfiAgent-DABench](https://proceedings.mlr.press/v235/hu24s.html) — Tests whether agents can run Python on CSV files and return the requested answer. <sub>[ICML 2024](docs/papers.md#p11) · [Benchmark](docs/benchmarks.md#b05)</sub>
- [DataLab](https://doi.org/10.1109/ICDE65448.2025.00326) — Connects preparation, analysis and visualization in a shared, editable notebook. <sub>[ICDE 2025](docs/papers.md#p51)</sub>
- [Analytic Agent](https://arxiv.org/abs/2605.21027) — Answers metric questions through existing analytics APIs within the caller’s permissions. <sub>[arXiv 2026](docs/papers.md#p52)</sub>
- [QwenPaw-Data](https://arxiv.org/abs/2607.11019) — Traces reports and charts back to metric definitions, source data and analysis steps. <sub>[arXiv 2026](docs/papers.md#p74)</sub>
- [Argo-Bench](https://arxiv.org/abs/2610.02122) — Scores predictions and budget decisions against hidden outcomes in a simulated delivery business. <sub>[arXiv 2026](docs/papers.md#p80) · [Benchmark](docs/benchmarks.md#b18)</sub>
- [OpenAI Data Agent](https://openai.com/index/inside-our-in-house-data-agent/) — Traces table creation code to distinguish similar schemas with different populations. <sub>[OpenAI](docs/reports.md#i11)</sub>
- [Claude Tag](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions) — Uses team instructions and incident history to explain metric changes in Slack. <sub>[Anthropic](docs/reports.md#i12)</sub>
- [Vera](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/) — Uses questions reviewed by business owners to test table selection and metric definitions. <sub>[DoorDash 2026-09-16](docs/reports.md#i15)</sub>
- [ChatGPT Work](https://openai.com/index/put-data-to-work/) — Turns follow-up questions about metrics into editable dashboards backed by connected company data. <sub>[OpenAI](docs/reports.md#i21)</sub>
- [DB-GPT](https://github.com/eosphoros-ai/DB-GPT) — Combines versioned metrics with reusable workflows and keeps SQL and results for review. <sub>[Details](docs/projects.md#o01)</sub>
- [PandasAI](https://github.com/Sinaptik-AI/pandas-ai) — Queries dataframes and creates charts with DuckDB and Python. <sub>[Details](docs/projects.md#o07)</sub>
- [Datus Agent](https://github.com/Datus-ai/Datus-agent) — Matches questions to known metrics and reports when the available definitions are insufficient. <sub>[Details](docs/projects.md#o19)</sub>
- [nao](https://github.com/getnao/nao) — Joins warehouse results with local files in DuckDB and builds shareable reports. <sub>[Details](docs/projects.md#o20)</sub>
- [Lightdash](https://github.com/lightdash/lightdash) — Shares metric definitions between dashboards and analytics agents through dbt or YAML. <sub>[Details](docs/projects.md#o24)</sub>
- [Data Formulator](https://github.com/microsoft/data-formulator) — Branches from earlier analysis steps to compare transformations and charts side by side. <sub>[Details](docs/projects.md#o34)</sub>
- [DABstep](https://huggingface.co/blog/dabstep) — DABstep combines synthetic payment records, fee rules and manuals. Its grader uses adaptive numeric tolerances, fuzzy text matching and element-wise list comparison. <sub>[Details](docs/benchmarks.md#b25)</sub>

### Combining data sources

- [Data Agent Benchmark](https://aclanthology.org/2026.emnlp-main.1872/) — Tests joins across database systems when keys use different formats and some facts live in text. <sub>[EMNLP 2026](docs/papers.md#p15) · [Code](docs/projects.md#o30) · [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08)</sub>
- [UniDataBench](https://aclanthology.org/2026.acl-long.1556/) — Tests whether agents can recover trends across structured records and documents. <sub>[ACL 2026](docs/papers.md#p78) · [Benchmark](docs/benchmarks.md#b21)</sub>
- [DataSpace](https://arxiv.org/abs/2608.03451) — Requires agents to assemble a complete CSV from databases, files, documents and video. <sub>[arXiv 2026](docs/papers.md#p79) · [Code](docs/projects.md#o31) · [Benchmark](docs/benchmarks.md#b19)</sub>
- [MindsHub](https://github.com/mindsdb/mindshub) — Pushes operations to source databases and joins intermediate results locally. <sub>[Details](docs/projects.md#o08)</sub>
- [DataFoundry](https://github.com/datagallery-ai/DataAgent) — Branches an analysis at checkpoints and supports follow-ups on selected result cells. <sub>[Details](docs/projects.md#o18)</sub>

### Data science and modeling

- [DA-Code](https://aclanthology.org/2024.emnlp-main.748/) — Evaluates data wrangling, visualization and modeling through the artifacts agents produce. <sub>[EMNLP 2024](docs/papers.md#p85) · [Benchmark](docs/benchmarks.md#b24)</sub>
- [DSAgentBench](https://aclanthology.org/2026.emnlp-main.107/) — Tests end-to-end data science through desktop editors, notebooks, browsers and terminals. <sub>[EMNLP 2026](docs/papers.md#p86) · [Benchmark](docs/benchmarks.md#b26)</sub>
- [Data Agent Kit](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit) — Turns a fraud analysis notebook into a daily pipeline for reviewing transactions. <sub>[Google Cloud](docs/reports.md#i17)</sub>
- [DeepAnalyze](https://github.com/ruc-datalab/DeepAnalyze) — Runs iterative Python analyses across CSV and Excel files, from preparation to modeling. <sub>[Details](docs/projects.md#o22)</sub>

[Full topic index](docs/topics/agentic-analytics.md) · [↑ Back to contents](#top)

<a id="reliability"></a>

## Reliability & Evaluation

### Verifying results

- [PV-SQL](https://aclanthology.org/2026.findings-acl.1286/) — Checks generated SQL against explicit constraints after probing the database for values. <sub>[Findings of ACL 2026](docs/papers.md#p34)</sub>
- [GBV-SQL](https://aclanthology.org/2026.acl-long.837/) — Translates SQL back into words to check that it answers the original question. <sub>[ACL 2026](docs/papers.md#p35)</sub>
- [ByteDance Data Agent](https://arxiv.org/abs/2612.10222) — Checks evidence, plan constraints and outcomes in analytics and job diagnosis. <sub>[arXiv 2026](docs/papers.md#p59)</sub>

### Deciding when to abstain

- [RTS](https://doi.org/10.1145/3709719) — Flags uncertain schema choices so a system can abstain or request confirmation. <sub>[PACMMOD (SIGMOD) 2025](docs/papers.md#p36)</sub>
- [FINCH 2.0](https://arxiv.org/abs/2612.14463) — Tests when to query, clarify or abstain in financial conversations. <sub>[arXiv 2026](docs/papers.md#p60) · [Benchmark](docs/benchmarks.md#b14)</sub>
- [SQLConsensus](https://arxiv.org/abs/2612.05176) — Combines agreement on results and clause structure to prioritize queries for review. <sub>[arXiv 2026](docs/papers.md#p62)</sub>
- [RefGRPO](https://arxiv.org/abs/2606.14211) — Rewards agents for recognizing both correct answers and their own mistakes. <sub>[arXiv 2026](docs/papers.md#p68)</sub>

### Diagnosing and fixing errors

- [DiagSQL](https://neurips.cc/virtual/2026/poster/155455) — Diagnoses semantic errors and explains how a generator can revise the query. <sub>[NeurIPS 2026](docs/papers.md#p66) · [Code](docs/projects.md#o36)</sub>
- [SQLens](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html) — Uses query plans and metadata to detect SQL that runs but answers the wrong question. <sub>[NeurIPS 2025](docs/papers.md#p70)</sub>
- [SWE-SQL](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) — Recreates reported SQL failures and checks repairs against task-specific tests. <sub>[NeurIPS 2025](docs/papers.md#p71) · [BIRD-CRITIC](docs/benchmarks.md#b22)</sub>

### Permissions and business rules

- [Warehouse Data Access](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/) — Evaluates preview requests against the requester’s purpose and the data owner’s procedures. <sub>[Meta](docs/reports.md#i25)</sub>

### Evaluation and monitoring

- [ROSE](https://aclanthology.org/2026.acl-long.257/) — Challenges apparent SQL matches to flag ambiguous questions and faulty references. <sub>[ACL 2026](docs/papers.md#p37)</sub>
- [GEX](https://arxiv.org/abs/2612.11688) — Renames tables and identifiers to test whether correct answers depend on hidden schema knowledge. <sub>[arXiv 2026](docs/papers.md#p61)</sub>
- [SQL Tool Ablation](https://arxiv.org/abs/2611.41327) — Isolates the value of column mappings from the effect of translating a semantic query. <sub>[arXiv 2026](docs/papers.md#p63)</sub>
- [CAREFUL](https://neurips.cc/virtual/2026/poster/139633) — Tests database actions against permissions, concurrent changes, business rules and resource limits. <sub>[NeurIPS 2026](docs/papers.md#p69) · [Benchmark](docs/benchmarks.md#b15)</sub>
- [Cortex Analyst Evaluations](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations) — Withholds test queries from examples and reruns them after semantic view changes. <sub>[Snowflake](docs/reports.md#i09)</sub>
- [Agentic Analytics Benchmark](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist) — Compares answer quality, turns, latency and cost in a synthetic warehouse. <sub>[ClickHouse](docs/reports.md#i16)</sub>
- [BigQuery & Looker](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker) — Separates operational traces from conversation logs and limits estimated scan volume. <sub>[Google Cloud](docs/reports.md#i18)</sub>
- [Data Agent Simulation](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents) — Simulates conflicting definitions and duplicate rows to check whether tests expose common mistakes. <sub>[Google Cloud](docs/reports.md#i19)</sub>
- [Data Agent MNIST](https://github.com/ClickHouse/data-agent-mnist) — Compares agents on a warehouse snapshot using multiple models to score data and written answers. <sub>[Details](docs/projects.md#o32)</sub>

[Full topic index](docs/topics/reliability.md) · [↑ Back to contents](#top)

<a id="preparation"></a>

## Data Preparation

- [DocETL](https://doi.org/10.14778/3746405.3746426) — Compares extraction and chunking strategies on a sample before processing a document collection. <sub>[PVLDB 2025](docs/papers.md#p43) · [Code](docs/projects.md#o13)</sub>
- [AutoPrep](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf) — Derives and normalizes columns based on the question a table must answer. <sub>[PVLDB 2025](docs/papers.md#p44)</sub>
- [Data Agent Kit](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) — Generates dbt transformations, BigQuery SQL and modeling notebooks with stepwise checks. <sub>[Details](docs/projects.md#o33)</sub>

[Full topic index](docs/topics/preparation.md) · [↑ Back to contents](#top)

<a id="management"></a>

## Data Management

- [D-Bot](https://doi.org/10.14778/3675034.3675043) — Correlates alerts, runtime metrics and logs to diagnose database incidents. <sub>[PVLDB 2024](docs/papers.md#p57)</sub>

[Full topic index](docs/topics/management.md) · [↑ Back to contents](#top)

<a id="guides"></a>

## Surveys & Tutorials

- [Text-to-SQL Survey](https://doi.org/10.1145/3737873) — Compares prompting and fine-tuning approaches to Text-to-SQL. <sub>[ACM Computing Surveys 2025](docs/papers.md#p47)</sub>
- [Reasoning and Efficiency in Text-to-SQL](https://www.mdpi.com/2079-9292/15/21/5003) — Explains how retries, candidate budgets and verification costs affect system comparisons. <sub>[Electronics 2026](docs/papers.md#p48)</sub>
- [A Survey of Data Agents](https://arxiv.org/abs/2510.23587) — Defines six levels of autonomy by who makes decisions and carries out each data task. <sub>[arXiv 2026](docs/papers.md#p83)</sub>
- [Data Agents: Levels, State of the Art, and Open Problems](https://arxiv.org/abs/2602.04261) — Uses diagnosis, preparation and reporting examples to explain how human oversight changes across autonomy levels. <sub>[SIGMOD 2026](docs/papers.md#p84)</sub>
- [Awesome Data Agent Papers](https://github.com/SJTU-DMTai/Awesome-Data-Agent-Papers) — A research reading list organized by area, with links to papers and implementations. <sub>[Details](docs/resources.md#w06)</sub>
- [Analytics Agent Articles](https://github.com/GetCassis/analytics-agent-articles) — A collection of engineering articles about building analytics agents, organized by team and problem. <sub>[Details](docs/resources.md#w09)</sub>
- [The Data Engineering Handbook](https://github.com/DataExpert-io/data-engineer-handbook) — This data engineering guide links to a roadmap for newcomers and lists course introductions and software requirements for beginner and intermediate boot camps. Readers can browse hands-on projects, book recommendations, interview tips, company engineering blogs and white papers, or find tools by category, including workflow orchestration, data warehousing and data quality. <sub>[Details](docs/resources.md#w15)</sub>
- [Awesome Text2SQL](https://github.com/eosphoros-ai/Awesome-Text2SQL) — This Text-to-SQL guide groups research by surveys, classic models, foundation models, and fine-tuning. Readers can find papers, code, and dataset links for benchmarks such as Spider, compare the definitions of execution accuracy and exact match, and explore fine-tuning tools in the projects section. <sub>[Details](docs/resources.md#w16)</sub>
- [Awesome-LLM-based-Text2SQL](https://github.com/DEEP-PolyU/Awesome-LLM-based-Text2SQL) — This collection groups papers on LLM-based text-to-SQL by in-context learning and fine-tuning. It lists surveys, original datasets, and datasets with additional annotations. Readers can compare results on benchmarks such as BIRD and Spider and follow links to papers, code, and open-source projects. <sub>[Details](docs/resources.md#w17)</sub>
- [Awesome Data Agents](https://github.com/HKUSTDial/awesome-data-agents) — This companion to A Survey of Data Agents organizes papers by autonomy level and task, including database tuning, data cleaning, text-to-SQL, and report generation. It also links to comparisons of research prototypes and commercial products, benchmarks, and slides from the SIGMOD 2026 tutorial. <sub>[Details](docs/resources.md#w18)</sub>

### Literature Search & Further Reading

[CCF Recommended International Conferences and Journals](docs/resources.md#w01) · [ACL Anthology](docs/resources.md#w02) · [Proceedings of the VLDB Endowment (PVLDB)](docs/resources.md#w03) · [Proceedings of Machine Learning Research (PMLR)](docs/resources.md#w04) · [dblp: computer science bibliography](docs/resources.md#w05) · [arXiv](docs/resources.md#w07) · [ACM Digital Library](docs/resources.md#w08) · [NeurIPS 2026 · Downloads](docs/resources.md#w10) · [OpenReview](docs/resources.md#w11) · [Awesome Finance Agents](docs/resources.md#w12) · [Awesome AI Agents](docs/resources.md#w13) · [Awesome List of AI Agents](docs/resources.md#w14)

[↑ Back to contents](#top) · [简体中文](README.zh-CN.md) · [Contribute](https://github.com/Ran2424/awesome-data-agent/issues/new/choose)
