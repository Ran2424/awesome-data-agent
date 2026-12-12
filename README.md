<h1 align="center">Awesome Data Agent</h1>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center">Curated papers, open-source projects, benchmarks and industry case studies on data agents.</p>

Data agents break complex tasks into steps, run SQL or Python with tools, and adjust their plans based on the results. These tasks range from data management and preparation to querying and analysis.

<a id="top"></a>

### Getting Started

Start with [surveys and tutorials](#guides) or explore [case studies from Uber and DoorDash](docs/systems.md).

### Data Agents at a Glance

```mermaid
flowchart TB
  subgraph data["Data foundations"]
    direction LR
    M("Data management<br/>Monitor databases") ~~~ P("Data preparation<br/>Clean and transform data")
  end
  subgraph agent["Querying and analysis"]
    direction LR
    A("01 Grounding<br/>Identify tables and metrics")
    B("02 Query generation<br/>Translate requests into SQL")
    C("03 Agentic execution<br/>Run tools and analyze data")
    A --> B --> C
  end
  D("04 Evaluation<br/>Verify results, trace errors")
  data --> agent --> D
  D -. Revise the plan .-> agent
  style data fill:#f6f8fa,stroke:#b6c4d1,color:#34455b
  style agent fill:#eff6ff,stroke:#81aae3,color:#173d73
  classDef source fill:#fff,stroke:#91a4b7,color:#253850
  classDef step fill:#fff,stroke:#5284ce,color:#163f78
  class M,P source
  class A,B,C step
  style D fill:#e2f7f0,stroke:#309882,color:#075e52
  linkStyle 1,2 stroke:#5284ce,stroke-width:1.5px
```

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

- [LlamaIndex](https://github.com/run-llama/llama_index) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Finds relevant tables and uses entities from SQL results to search documents. <sub>[Details](docs/projects.md#o09)</sub>

### Matching tables and columns

- [Schema GNN](https://aclanthology.org/P19-1448/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Encodes tables, columns and key relationships with a graph neural network to generate SQL for unseen databases. <sub>[ACL 2019](docs/papers.md#p04)</sub>
- [RAT-SQL](https://aclanthology.org/2020.acl-main.677/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Links question words to columns and values while encoding key relationships. <sub>[ACL 2020](docs/papers.md#p05)</sub>
- [LinkAlign](https://aclanthology.org/2025.emnlp-main.51/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses multi-round retrieval, irrelevant-information filtering and schema extraction to identify the relevant database, tables and columns. <sub>[EMNLP 2025](docs/papers.md#p16) · [Code](docs/projects.md#o15)</sub>
- [DSR-SQL](https://aclanthology.org/2026.emnlp-main.1688/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Generates SQL from pruned and full schemas, then refines and merges candidates using execution feedback to recover missed schema elements. <sub>[EMNLP 2026](docs/papers.md#p18)</sub>
- [DRAG](https://aclanthology.org/2026.findings-emnlp.1971/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Introduces BIRD-Ent and Spider-Ent and retrieves schema and scattered business knowledge separately before SQL generation. <sub>[Findings of EMNLP 2026](docs/papers.md#p24) · [BIRD-Ent](docs/benchmarks.md#b09) · [Spider-Ent](docs/benchmarks.md#b10)</sub>
- [CHESS](https://arxiv.org/abs/2405.16755) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Coordinates four specialized agents for value and metadata retrieval, schema pruning, candidate generation and natural-language unit testing. <sub>[arXiv 2024](docs/papers.md#p55)</sub>

### Matching stored values

- [VLD-Bench](https://doi.org/10.1145/3802029) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compares value-linking methods and tests whether they match stored values across 18 types of linguistic discrepancies in VLD-Bench. <sub>[PACMMOD (SIGMOD) 2026](docs/papers.md#p19) · [Benchmark](docs/benchmarks.md#b11)</sub>
- [FLINT](https://aclanthology.org/2026.emnlp-industry.42/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Resolves opaque financial IDs and complex joins through reference-table lookup, query-template retrieval and foreign-key traversal. <sub>[EMNLP Industry 2026](docs/papers.md#p20)</sub>

### Retrieving rules and examples

- [DCG-SQL](https://aclanthology.org/2025.acl-long.748/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Retrieves examples whose questions connect to tables and columns in similar ways. <sub>[ACL 2025](docs/papers.md#p17)</sub>
- [ADEPT-SQL](https://aclanthology.org/2025.acl-demo.27/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines domain terminology expansion, schema alignment and historical query retrieval to ground SQL generation by smaller open-source models. <sub>[ACL System Demonstrations 2025](docs/papers.md#p21)</sub>
- [LinkedIn Text-to-SQL](https://arxiv.org/abs/2507.14372) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Builds a knowledge graph from enterprise metadata, query logs, documents and code to support context retrieval, SQL generation and repair. <sub>[AAE Workshop @ KDD 2025](docs/papers.md#p22)</sub>
- [EntSQL](https://arxiv.org/abs/2606.03363) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates whether models can ground SQL generation in metric definitions and reporting rules found in long proprietary business documents. <sub>[arXiv 2026](docs/papers.md#p23) · [Benchmark](docs/benchmarks.md#b12)</sub>
- [PASCAL](https://aclanthology.org/2026.emnlp-main.465/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Weighs the cost of inspecting tables, reading documents and asking for clarification. <sub>[EMNLP 2026](docs/papers.md#p33)</sub>
- [Cortex Analyst Verified Queries](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Stores reviewed question–SQL pairs and identifies which example informed a new answer. <sub>[Snowflake](docs/reports.md#i01)</sub>
- [Genie Agent](https://docs.databricks.com/aws/en/genie-agents/best-practices) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Configures synonyms, metric expressions and regression cases for recurring business questions. <sub>[Databricks](docs/reports.md#i02)</sub>
- [BigQuery Conversational Analytics](https://docs.cloud.google.com/bigquery/docs/conversational-analytics) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Combines prejoined views, glossaries and verified queries to keep metric definitions consistent. <sub>[Google Cloud](docs/reports.md#i03)</sub>
- [Select AI](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Exposes key metadata and encodes recurring joins and formulas in database views. <sub>[Oracle](docs/reports.md#i08)</sub>
- [DataHub Analytics Agent](https://datahub.com/blog/datahub-analytics-agent/) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Checks business definitions, ownership and data freshness before generating SQL. <sub>[DataHub](docs/reports.md#i22)</sub>
- [Open Source Analytics Agents](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Starts with one frequent question and tests rule changes against reference SQL. <sub>[nao](docs/reports.md#i23)</sub>
- [DataHub Analytics Agent](https://github.com/datahub-project/analytics-agent) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Proposes catalog updates from corrections made during an analytics conversation. <sub>[Details](docs/projects.md#o21)</sub>

### Defining business metrics

- [Looker Conversational Analytics](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Maps business terms to LookML dimensions and measures and clarifies ambiguous values. <sub>[Google Cloud](docs/reports.md#i04)</sub>
- [Google Data Cloud](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Connects metrics to source tables and join paths and tracks agent configurations across environments. <sub>[Google Cloud](docs/reports.md#i20)</sub>
- [WrenAI](https://github.com/Canner/WrenAI) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Defines metrics and relationships in MDL and compiles logical SQL for the target database. <sub>[Details](docs/projects.md#o02)</sub>
- [Cube](https://github.com/cube-js/cube) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Shares metrics, joins and access rules across BI tools and agents. <sub>[Details](docs/projects.md#o12)</sub>
- [Semantic Model Generator](https://github.com/Snowflake-Labs/semantic-model-generator) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Drafts semantic models from Snowflake tables and views, a task now handled by Snowsight. <sub>[Details](docs/projects.md#o35)</sub>

### Connecting business entities

- [Fabric Ontology](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Resolves business entities to data sources and traces incorrect mappings through run history. <sub>[Microsoft](docs/reports.md#i06)</sub>
- [AIP Analyst](https://www.palantir.com/docs/foundry/aip-analyst/capabilities) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Follows relationships between business objects and aggregates the resulting sets. <sub>[Palantir](docs/reports.md#i07)</sub>

[Full topic index](docs/topics/understanding.md) · [↑ Back to contents](#top)

<a id="query-generation"></a>

## Query Generation & Reasoning

### Text-to-SQL

- [Seq2SQL](https://arxiv.org/abs/1709.00103) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Predicts the aggregation, target column and filters separately, using SQL execution feedback to learn filter generation. <sub>[arXiv 2017](docs/papers.md#p01) · [WikiSQL](docs/benchmarks.md#b01)</sub>
- [PICARD](https://aclanthology.org/2021.emnlp-main.779/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Rejects invalid SQL tokens during generation by parsing each partial query. <sub>[EMNLP 2021](docs/papers.md#p06)</sub>
- [RESDSQL](https://arxiv.org/abs/2302.05965) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Ranks schema elements and drafts a query skeleton before filling in SQL. <sub>[AAAI 2023](docs/papers.md#p07)</sub>
- [BIRD](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Measures accuracy and runtime on large databases with messy values and domain-specific rules. <sub>[NeurIPS 2023](docs/papers.md#p08) · [Benchmark](docs/benchmarks.md#b04)</sub>
- [DAIL-SQL](https://doi.org/10.14778/3641204.3641221) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Chooses examples by question similarity and SQL structure to keep prompts short. <sub>[PVLDB 2024](docs/papers.md#p10)</sub>
- [QueryGPT](https://www.uber.com/us/en/blog/query-gpt/) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Narrows retrieval by business intent and asks users to confirm tables before writing SQL. <sub>[Uber](docs/reports.md#i24)</sub>
- [Dataherald](https://github.com/Dataherald/dataherald) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Retrieves table descriptions and sample queries, then revises SQL after trial runs. <sub>[Details](docs/projects.md#o04)</sub>
- [Vanna (archived)](https://github.com/vanna-ai/vanna) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Checks tool access by user group and exposes result previews and CSV files for plotting. <sub>[Details](docs/projects.md#o05)</sub>
- [SQLBot](https://github.com/dataease/SQLBot) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Resolves follow-up questions and matches business terms to tables and example queries. <sub>[Details](docs/projects.md#o23)</sub>

### Answering questions over tables

- [StructGPT](https://aclanthology.org/2023.emnlp-main.574/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Reads selected parts of graphs, tables or databases to decide what evidence to fetch next. <sub>[EMNLP 2023](docs/papers.md#p09)</sub>
- [TAG](https://arxiv.org/abs/2408.14717) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines database operations with language reasoning to answer questions over text and structured fields. <sub>[arXiv 2024](docs/papers.md#p12)</sub>
- [ReAcTable](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Chooses SQL or Python based on intermediate tables, transforming data iteratively to answer table questions. <sub>[PVLDB 2024](docs/papers.md#p46)</sub>

### Complex queries

- [Spider](https://aclanthology.org/D18-1425/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests joins and nested queries on databases held out from training. <sub>[EMNLP 2018](docs/papers.md#p02) · [Benchmark](docs/benchmarks.md#b02)</sub>
- [Spider 2.0](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests enterprise SQL workflows that require project code, dialect documentation and repeated queries. <sub>[ICLR 2025](docs/papers.md#p13) · [Benchmark](docs/benchmarks.md#b06)</sub>
- [SGU-SQL](https://proceedings.mlr.press/v267/zhang25k.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Aligns question and schema graphs to break complex SQL into smaller tasks. <sub>[ICML 2025](docs/papers.md#p26)</sub>
- [DevRev NL2SQL](https://arxiv.org/abs/2609.04641) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Introduces a nested enterprise-schema benchmark and a cost-aware single-generation agent using on-demand metadata, join and grain checks, and error repair. <sub>[arXiv 2026](docs/papers.md#p75) · [Benchmark](docs/benchmarks.md#b20)</sub>

### Rewriting and compiling queries

- [QBridge](https://aclanthology.org/2026.acl-long.402/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Rewrites questions into a SQL-aligned Gold Query representation and refines queries using execution and semantic feedback. <sub>[ACL 2026](docs/papers.md#p27)</sub>
- [LOTUS](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Adds natural-language criteria to semantic operators such as filters, joins and aggregations, optimizing cost under operator-level statistical accuracy guarantees. <sub>[PVLDB 2025](docs/papers.md#p45)</sub>
- [QUVI](https://arxiv.org/abs/2606.31041) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Lets an agent express intent as semantic model queries (SMQs), compiles them deterministically into dialect-specific SQL, and supports further composition and execution. <sub>[arXiv 2026](docs/papers.md#p53)</sub>
- [PARROT](https://arxiv.org/abs/2509.23338) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Checks that translated SQL runs on the target system and preserves results. <sub>[arXiv 2025](docs/papers.md#p72) · [Benchmark](docs/benchmarks.md#b23)</sub>
- [MetricFlow](https://github.com/dbt-labs/metricflow) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Plans joins and aggregations from requested metrics, dimensions and date ranges. <sub>[Details](docs/projects.md#o11)</sub>

### Training models and generating data

- [OmniSQL](https://doi.org/10.14778/3749646.3749723) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Synthesizes 2.5 million database, question, SQL and reasoning examples to train open-source OmniSQL models. <sub>[PVLDB 2025](docs/papers.md#p38)</sub>
- [OpenSQL](https://doi.org/10.14778/3801059.3801074) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Expands limited question–SQL pairs into intermediate supervision for schema linking, query reasoning and candidate selection. <sub>[PVLDB 2026](docs/papers.md#p39)</sub>
- [STaR-SQL](https://aclanthology.org/2025.acl-long.1187/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains a generator on successful reasoning traces and a verifier on both successes and failures. <sub>[ACL 2025](docs/papers.md#p40)</sub>
- [CAPER](https://arxiv.org/abs/2606.03327) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Learns to flag faulty SQL clauses and score intermediate generation steps. <sub>[arXiv 2026](docs/papers.md#p65)</sub>
- [BIRD-RL](https://arxiv.org/abs/2610.29426) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines trajectory-isolated database reuse with staged reinforcement learning for multi-turn SQL debugging and generation in stateful environments. <sub>[arXiv 2026](docs/papers.md#p67)</sub>
- [MSI-SQL](https://aclanthology.org/2026.findings-emnlp.2390/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Iteratively generates and verifies training examples, anchors reasoning with masked SQL completion, and selects queries through mask-augmented consistency. <sub>[Findings of EMNLP 2026](docs/papers.md#p73)</sub>
- [TSSDA](https://arxiv.org/abs/2611.02132) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Autonomously generates diverse time-series question–SQL pairs under syntactic and semantic constraints to build the TERN benchmark. <sub>[arXiv 2026](docs/papers.md#p81) · [TERN](docs/benchmarks.md#b17)</sub>
- [SQLCoder](https://github.com/defog-ai/sqlcoder) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Generates SQL from a question and database schema using Defog’s specialized models. <sub>[Details](docs/projects.md#o06)</sub>

### Choosing a query

- [Alpha-SQL](https://proceedings.mlr.press/v267/li25dt.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses Monte Carlo tree search to explore SQL construction paths and scores candidates using execution results without fine-tuning. <sub>[ICML 2025](docs/papers.md#p25)</sub>
- [JudgeSQL](https://aclanthology.org/2026.emnlp-main.1880/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Groups SQL candidates by execution result and combines pairwise judge preferences with group size in a weighted tournament. <sub>[EMNLP 2026](docs/papers.md#p50)</sub>
- [XiYan-SQL](https://github.com/XGenerationLab/XiYan-SQL) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Generates SQL through multiple paths and ranks candidates after execution-based repairs. <sub>[Details](docs/projects.md#o03)</sub>

[Full topic index](docs/topics/query-generation.md) · [↑ Back to contents](#top)

<a id="agentic-analytics"></a>

## Agentic Execution & Analytics

### Exploring databases with tools

- [SDE-SQL](https://aclanthology.org/2026.acl-long.116/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses self-driven SQL probes to learn database contents and refine queries without in-context question–SQL demonstrations. <sub>[ACL 2026](docs/papers.md#p28)</sub>
- [SQL-TRAIL](https://aclanthology.org/2026.acl-long.1677/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses multi-turn reinforcement learning to train database exploration and feedback-driven repair, adapting the turn budget to question difficulty. <sub>[ACL 2026](docs/papers.md#p29)</sub>
- [Holmes-SQL](https://aclanthology.org/2026.emnlp-main.1267/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses fictional investigations to test how agents collect and weigh evidence across queries. <sub>[EMNLP 2026](docs/papers.md#p49)</sub>
- [ReFoRCE](https://arxiv.org/abs/2502.00675) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compresses large schemas, generates and refines SQL candidates in parallel, and uses execution voting with further column exploration for ambiguous cases. <sub>[arXiv 2025](docs/papers.md#p54)</sub>
- [APEX-SQL](https://doi.org/10.1145/3770855.3818075) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses logical plans to form data hypotheses, parallel profiling to verify columns and relationships, and exploration directives to generate and refine SQL. <sub>[KDD 2026](docs/papers.md#p76) · [Code](docs/projects.md#o26)</sub>
- [PExA](https://aclanthology.org/2026.acl-short.48/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Runs independent SQL probes in parallel before assembling the final query. <sub>[ACL 2026](docs/papers.md#p77)</sub>
- [Fabric Data Agent](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Scopes data sources and routes questions to SQL examples or predefined DAX queries. <sub>[Microsoft](docs/reports.md#i05)</sub>
- [LangChain SQLDatabaseToolkit](https://github.com/langchain-ai/langchain) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Provides tools to list tables, inspect schemas, check SQL and run queries. <sub>[Details](docs/projects.md#o10)</sub>
- [MCP Toolbox for Databases](https://github.com/googleapis/mcp-toolbox) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Exposes shared database connections and parameterized queries as tools for agents. <sub>[Details](docs/projects.md#o25)</sub>

### Planning and coordinating agents

- [MARS-SQL](https://proceedings.mlr.press/v306/yang26dh.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Separates schema grounding, generation and validation into three agents, training the generation agent with multi-turn reinforcement learning and execution feedback. <sub>[ICML 2026](docs/papers.md#p31) · [Code](docs/projects.md#o16)</sub>
- [SquRL](https://proceedings.mlr.press/v306/wang26eg.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses reinforcement learning to construct Text-to-SQL workflows dynamically for each question instead of relying on one fixed pipeline. <sub>[ICML 2026](docs/papers.md#p32)</sub>
- [MAC-SQL](https://aclanthology.org/2025.coling-main.36/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Splits complex questions into subqueries and revises the assembled SQL using SQLite feedback. <sub>[COLING 2025](docs/papers.md#p56)</sub>
- [Rethinking Decomposition](https://arxiv.org/abs/2611.38183) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compares direct generation and decomposition under controlled conditions and finds no statistically significant accuracy gain from decomposition in the pilot study. <sub>[arXiv 2026](docs/papers.md#p64)</sub>
- [Building Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Explains when to let an agent choose the next step and when to use a fixed workflow. <sub>[Anthropic](docs/reports.md#i26)</sub>
- [SquRL](https://github.com/Satissss/SquRL) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Trains a small model to assemble SQL workflows from parsing, generation and optimization components. <sub>[Details](docs/projects.md#o27)</sub>

### Clarifying requests

- [CoSQL](https://aclanthology.org/D19-1204/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates intent recognition, SQL generation and result explanation in multi-turn dialogues where SQL experts clarify user requests. <sub>[EMNLP-IJCNLP 2019](docs/papers.md#p03) · [Benchmark](docs/benchmarks.md#b03)</sub>
- [BIRD-INTERACT](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates exploration, clarification and CRUD tasks in an interactive database environment with a knowledge base and simulated users. <sub>[ICLR 2026](docs/papers.md#p14) · [Benchmark](docs/benchmarks.md#b07)</sub>
- [MTSQL-R1](https://aclanthology.org/2026.acl-long.1563/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains agents to iteratively generate, execute and refine SQL while using persistent dialogue memory to verify cross-turn coherence. <sub>[ACL 2026](docs/papers.md#p30)</sub>
- [ABISS](https://arxiv.org/abs/2607.23340) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses dynamic simulated users to evaluate whether agents recognize ambiguity or unanswerability and choose to clarify, generate SQL or explain why they cannot answer. <sub>[arXiv 2026](docs/papers.md#p82) · [Benchmark](docs/benchmarks.md#b16)</sub>
- [BIRD-INTERACT](https://github.com/bird-bench/BIRD-Interact) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Supports scripted dialogue and autonomous exploration with persistent database changes. <sub>[Details](docs/projects.md#o14)</sub>

### Reusing past experience

- [MERIT](https://aclanthology.org/2026.emnlp-main.1986/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Learns two memory retrieval policies with reinforcement learning: one for task-level strategies and another for turn-level experience. <sub>[EMNLP 2026](docs/papers.md#p41) · [Code](docs/projects.md#o29)</sub>
- [AgentSM](https://arxiv.org/abs/2601.15709) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Encodes prior exploration, execution and verification traces as reusable structured programs to reduce repeated database interactions. <sub>[arXiv 2026](docs/papers.md#p42)</sub>
- [FDABench2](https://arxiv.org/abs/2612.16865) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates procedural reuse, data-space understanding and adaptation to data or business-definition changes across sustained workloads. <sub>[arXiv 2026](docs/papers.md#p58) · [Benchmark](docs/benchmarks.md#b13)</sub>

### Business analysis and visualization

- [InfiAgent-DABench](https://proceedings.mlr.press/v235/hu24s.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates end-to-end CSV analysis in an executable environment, using standardized answer formats for automatic scoring. <sub>[ICML 2024](docs/papers.md#p11) · [Benchmark](docs/benchmarks.md#b05)</sub>
- [DataLab](https://doi.org/10.1109/ICDE65448.2025.00326) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Unifies data preparation, querying and visualization in an editable notebook, with enterprise knowledge and inter-agent information sharing. <sub>[ICDE 2025](docs/papers.md#p51)</sub>
- [Analytic Agent](https://arxiv.org/abs/2605.21027) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Answers metric questions through existing analytics APIs within the caller’s permissions. <sub>[arXiv 2026](docs/papers.md#p52)</sub>
- [QwenPaw-Data](https://arxiv.org/abs/2607.11019) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Organizes evidence with DataBridge, expert methods with Skill-Hub and execution with Host, continuously feeding analysis traces and feedback into reusable assets. <sub>[arXiv 2026](docs/papers.md#p74)</sub>
- [Argo-Bench](https://arxiv.org/abs/2610.02122) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Simulates an enterprise delivery platform and warehouse to evaluate predictions, analyses and budget decisions against hidden states and simulated outcomes. <sub>[arXiv 2026](docs/papers.md#p80) · [Benchmark](docs/benchmarks.md#b18)</sub>
- [OpenAI Data Agent](https://openai.com/index/inside-our-in-house-data-agent/) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Traces table creation code to distinguish similar schemas with different populations. <sub>[OpenAI](docs/reports.md#i11)</sub>
- [Claude Tag](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Uses team instructions and incident history to explain metric changes in Slack. <sub>[Anthropic](docs/reports.md#i12)</sub>
- [Vera](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Uses questions reviewed by business owners to test table selection and metric definitions. <sub>[DoorDash 2026-09-16](docs/reports.md#i15)</sub>
- [ChatGPT Work](https://openai.com/index/put-data-to-work/) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Turns follow-up questions about metrics into editable dashboards backed by connected company data. <sub>[OpenAI](docs/reports.md#i21)</sub>
- [DB-GPT](https://github.com/eosphoros-ai/DB-GPT) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Combines versioned metrics with reusable workflows and keeps SQL and results for review. <sub>[Details](docs/projects.md#o01)</sub>
- [PandasAI](https://github.com/Sinaptik-AI/pandas-ai) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Queries dataframes and creates charts with DuckDB and Python. <sub>[Details](docs/projects.md#o07)</sub>
- [Datus Agent](https://github.com/Datus-ai/Datus-agent) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Matches questions to known metrics and reports when the available definitions are insufficient. <sub>[Details](docs/projects.md#o19)</sub>
- [nao](https://github.com/getnao/nao) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Joins warehouse results with local files in DuckDB and builds shareable reports. <sub>[Details](docs/projects.md#o20)</sub>
- [Lightdash](https://github.com/lightdash/lightdash) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Shares metric definitions between dashboards and analytics agents through dbt or YAML. <sub>[Details](docs/projects.md#o24)</sub>
- [Data Formulator](https://github.com/microsoft/data-formulator) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Branches from earlier analysis steps to compare transformations and charts side by side. <sub>[Details](docs/projects.md#o34)</sub>
- [DABstep](https://huggingface.co/blog/dabstep) <img src="assets/icons/meter.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests whether agents can calculate fees and fraud rates from synthetic payment records, pricing rules and manuals. <sub>[Details](docs/benchmarks.md#b25)</sub>

### Combining data sources

- [Data Agent Benchmark](https://aclanthology.org/2026.emnlp-main.1872/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates whether agents can integrate fragmented, inconsistent data across heterogeneous databases and text to produce complete answers. <sub>[EMNLP 2026](docs/papers.md#p15) · [Code](docs/projects.md#o30) · [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08)</sub>
- [UniDataBench](https://aclanthology.org/2026.acl-long.1556/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates multi-source insight discovery using data synthesized from industry reports, and introduces ReActInsight for linkage discovery, goal decomposition and code repair. <sub>[ACL 2026](docs/papers.md#p78) · [Benchmark](docs/benchmarks.md#b21)</sub>
- [DataSpace](https://arxiv.org/abs/2608.03451) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Requires agents to assemble a complete CSV from databases, files, documents and video. <sub>[arXiv 2026](docs/papers.md#p79) · [Code](docs/projects.md#o31) · [Benchmark](docs/benchmarks.md#b19)</sub>
- [MindsHub](https://github.com/mindsdb/mindshub) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Pushes operations to source databases and joins intermediate results locally. <sub>[Details](docs/projects.md#o08)</sub>
- [DataFoundry](https://github.com/datagallery-ai/DataAgent) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Branches an analysis at checkpoints and supports follow-ups on selected result cells. <sub>[Details](docs/projects.md#o18)</sub>

### Data science and modeling

- [DA-Code](https://aclanthology.org/2024.emnlp-main.748/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates data wrangling, visualization and modeling through the artifacts agents produce. <sub>[EMNLP 2024](docs/papers.md#p85) · [Benchmark](docs/benchmarks.md#b24)</sub>
- [DSAgentBench](https://aclanthology.org/2026.emnlp-main.107/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests end-to-end data science through desktop editors, notebooks, browsers and terminals. <sub>[EMNLP 2026](docs/papers.md#p86) · [Benchmark](docs/benchmarks.md#b26)</sub>
- [Data Agent Kit](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Turns a fraud analysis notebook into a daily pipeline for reviewing transactions. <sub>[Google Cloud](docs/reports.md#i17)</sub>
- [DeepAnalyze](https://github.com/ruc-datalab/DeepAnalyze) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Runs iterative Python analyses across CSV and Excel files, from preparation to modeling. <sub>[Details](docs/projects.md#o22)</sub>

[Full topic index](docs/topics/agentic-analytics.md) · [↑ Back to contents](#top)

<a id="reliability"></a>

## Reliability & Evaluation

### Verifying results

- [PV-SQL](https://aclanthology.org/2026.findings-acl.1286/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Probes the database to clarify columns and values, then iteratively checks and refines SQL against a rule-derived checklist. <sub>[Findings of ACL 2026](docs/papers.md#p34)</sub>
- [GBV-SQL](https://aclanthology.org/2026.acl-long.837/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Translates SQL back into words to check that it answers the original question. <sub>[ACL 2026](docs/papers.md#p35)</sub>
- [ByteDance Data Agent](https://arxiv.org/abs/2612.10222) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses evidence, plan and outcome contracts for big-data diagnosis and analytics, with Pacta and deterministic compilation for semantically constrained SQL. <sub>[arXiv 2026](docs/papers.md#p59)</sub>

### Deciding when to abstain

- [RTS](https://doi.org/10.1145/3709719) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Detects uncertain schema-linking decisions to determine when to abstain or ask the user for confirmation. <sub>[PACMMOD (SIGMOD) 2025](docs/papers.md#p36)</sub>
- [FINCH 2.0](https://arxiv.org/abs/2612.14463) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests when to query, clarify or abstain in financial conversations. <sub>[arXiv 2026](docs/papers.md#p60) · [Benchmark](docs/benchmarks.md#b14)</sub>
- [SQLConsensus](https://arxiv.org/abs/2612.05176) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines agreement on results and clause structure to prioritize queries for review. <sub>[arXiv 2026](docs/papers.md#p62)</sub>
- [RefGRPO](https://arxiv.org/abs/2606.14211) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Rewards agents for recognizing both correct answers and their own mistakes. <sub>[arXiv 2026](docs/papers.md#p68)</sub>

### Diagnosing and fixing errors

- [DiagSQL](https://neurips.cc/virtual/2026/poster/155455) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains a SQL diagnostic validator with segmented rewards and error co-occurrence signals to provide targeted feedback and reduce reinforcement of incorrect reasoning. <sub>[NeurIPS 2026](docs/papers.md#p66) · [Code](docs/projects.md#o36)</sub>
- [SQLens](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines database and LLM error signals to detect semantically incorrect SQL clauses and guide iterative correction. <sub>[NeurIPS 2025](docs/papers.md#p70)</sub>
- [SWE-SQL](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Introduces BIRD-CRITIC for test-based repair of real SQL issues and a training environment for SQL debugging agents. <sub>[NeurIPS 2025](docs/papers.md#p71) · [BIRD-CRITIC](docs/benchmarks.md#b22)</sub>

### Permissions and business rules

- [Warehouse Data Access](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Evaluates preview requests against the requester’s purpose and the data owner’s procedures. <sub>[Meta](docs/reports.md#i25)</sub>

### Evaluation and monitoring

- [ROSE](https://aclanthology.org/2026.acl-long.257/) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Judges SQL against user intent, then uses the reference query to challenge the judgment and flag ambiguity or reference errors. <sub>[ACL 2026](docs/papers.md#p37)</sub>
- [GEX](https://arxiv.org/abs/2612.11688) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Introduces grounded execution match (GEX) to identify apparently correct SQL that relies on unretrieved tables or familiar identifier values. <sub>[arXiv 2026](docs/papers.md#p61)</sub>
- [SQL Tool Ablation](https://arxiv.org/abs/2611.41327) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses a read-only substitute that preserves schema information without translation to separate a tool's operational and informational contributions. <sub>[arXiv 2026](docs/papers.md#p63)</sub>
- [CAREFUL](https://neurips.cc/virtual/2026/poster/139633) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests database actions against permissions, concurrent changes, business rules and resource limits. <sub>[NeurIPS 2026](docs/papers.md#p69) · [Benchmark](docs/benchmarks.md#b15)</sub>
- [Cortex Analyst Evaluations](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Withholds test queries from examples and reruns them after semantic view changes. <sub>[Snowflake](docs/reports.md#i09)</sub>
- [Agentic Analytics Benchmark](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Compares answer quality, turns, latency and cost in a synthetic warehouse. <sub>[ClickHouse](docs/reports.md#i16)</sub>
- [BigQuery & Looker](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Separates operational traces from conversation logs and limits estimated scan volume. <sub>[Google Cloud](docs/reports.md#i18)</sub>
- [Data Agent Simulation](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents) <img src="assets/icons/graph.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Simulates conflicting definitions and duplicate rows to check whether tests expose common mistakes. <sub>[Google Cloud](docs/reports.md#i19)</sub>
- [Data Agent MNIST](https://github.com/ClickHouse/data-agent-mnist) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Compares agents on a warehouse snapshot using multiple models to score data and written answers. <sub>[Details](docs/projects.md#o32)</sub>

[Full topic index](docs/topics/reliability.md) · [↑ Back to contents](#top)

<a id="preparation"></a>

## Data Preparation

- [DocETL](https://doi.org/10.14778/3746405.3746426) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Automatically rewrites document-processing pipelines and evaluates candidate plans on samples using task-specific validation criteria. <sub>[PVLDB 2025](docs/papers.md#p43) · [Code](docs/projects.md#o13)</sub>
- [AutoPrep](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Derives and normalizes columns based on the question a table must answer. <sub>[PVLDB 2025](docs/papers.md#p44)</sub>
- [Data Agent Kit](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin) <img src="assets/icons/github.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Generates dbt transformations, BigQuery SQL and modeling notebooks with stepwise checks. <sub>[Details](docs/projects.md#o33)</sub>

[Full topic index](docs/topics/preparation.md) · [↑ Back to contents](#top)

<a id="management"></a>

## Data Management

- [D-Bot](https://doi.org/10.14778/3675034.3675043) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Extracts diagnostic knowledge, retrieves relevant tools and uses tree search and agent collaboration to identify root causes and propose remedies. <sub>[PVLDB 2024](docs/papers.md#p57)</sub>

[Full topic index](docs/topics/management.md) · [↑ Back to contents](#top)

<a id="guides"></a>

## Surveys & Tutorials

- [Text-to-SQL Survey](https://doi.org/10.1145/3737873) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compares prompting and fine-tuning approaches to Text-to-SQL. <sub>[ACM Computing Surveys 2025](docs/papers.md#p47)</sub>
- [Reasoning and Efficiency in Text-to-SQL](https://www.mdpi.com/2079-9292/15/21/5003) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Organizes Text-to-SQL by reasoning and efficiency objectives and compares evidence under different training, search and verification budgets. <sub>[Electronics 2026](docs/papers.md#p48)</sub>
- [A Survey of Data Agents](https://arxiv.org/abs/2510.23587) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Defines six levels of autonomy by who makes decisions and carries out each data task. <sub>[arXiv 2026](docs/papers.md#p83)</sub>
- [Data Agents: Levels, State of the Art, and Open Problems](https://arxiv.org/abs/2602.04261) <img src="assets/icons/file.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Maps data management, preparation and analysis systems to L0–L5 autonomy levels, highlighting the shift from predefined workflows to autonomous orchestration. <sub>[SIGMOD 2026](docs/papers.md#p84)</sub>

### Other Learning Resources

- [Awesome Data Agent Papers](https://github.com/SJTU-DMTai/Awesome-Data-Agent-Papers) — A research reading list organized by area, with links to papers and implementations.
- [Analytics Agent Articles](https://github.com/GetCassis/analytics-agent-articles) — A collection of engineering articles about building analytics agents, organized by team and problem.
- [Awesome Finance Agents](https://github.com/aowang-ai/awesome-finance-agents) — Groups finance agents, data tools and benchmarks by business function.
- [Awesome AI Agents](https://github.com/e2b-dev/awesome-ai-agents) — Lists open-source and commercial agents by use case with documentation and repository links.
- [Awesome List of AI Agents](https://github.com/slavakurilyak/awesome-ai-agents) — Organizes agent repositories by technical category and GitHub star growth.
- [The Data Engineering Handbook](https://github.com/DataExpert-io/data-engineer-handbook) — Guides readers through data engineering tools and workflows with a learning roadmap and hands-on projects.
- [Awesome Text2SQL](https://github.com/eosphoros-ai/Awesome-Text2SQL) — Organizes Text-to-SQL tutorials and papers by model family and training approach.
- [Awesome-LLM-based-Text2SQL](https://github.com/DEEP-PolyU/Awesome-LLM-based-Text2SQL) — Groups Text-to-SQL papers, datasets and projects by in-context learning and fine-tuning methods.
- [Awesome Data Agents](https://github.com/HKUSTDial/awesome-data-agents) — Indexes papers, case studies and SIGMOD tutorial slides by agent autonomy and data task.

[↑ Back to contents](#top) · [简体中文](README.zh-CN.md) · [Contribute](https://github.com/Ran2424/awesome-data-agent/issues/new/choose)
