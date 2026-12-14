<h1 align="center">Awesome Data Agent</h1>

<p align="center"><strong>English</strong> · <a href="README.zh-CN.md">简体中文</a></p>

<p align="center"><strong>From Text-to-SQL to data agents, we track advances in research and practice.</strong></p>

This project explores how AI can understand data, retrieve the information it needs, and perform accurate, reliable queries and analyses. Research continues to expand the capabilities and applications of data agents. Tasks range from translating natural language into SQL to performing complex analyses that combine business knowledge, tool use, and feedback from execution.

We maintain a collection of research papers, technical reports, open-source projects, datasets, and benchmarks. Our summaries draw on the original sources to explain the key ideas, methods, and implementation details behind each contribution and show how research and industry practice are evolving.

<a id="top"></a>

### Getting Started

[Surveys & Tutorials](#guides) · [Systems & Industry Case Studies](docs/systems.md)

### Data Agents at a Glance

![Data Agents at a Glance](assets/overview.en.svg)

Access checks, verification and monitoring span all three activities. Results can prompt an agent to revisit its choice of tables or revise a query.

### Research Topics

01　**[<img src="assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> Data Understanding & Grounding](#understanding)**<br>
　　Which sources, tables and fields answer the question, and how does the business define their values and metrics?

02　**[<img src="assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> Query Generation & Reasoning](#query-generation)**<br>
　　How can a system turn a request into SQL, a semantic query or a computation that answers it correctly?

03　**[<img src="assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> Agentic Execution & Analytics](#agentic-analytics)**<br>
　　How can an agent plan a task, use tools, explore data and adapt its analysis as results come in?

04　**[<img src="assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> Trustworthiness, Security & Evaluation](#reliability)**<br>
　　How can we verify results, protect data access and operations, and evaluate agent performance?

### Related Areas

[Data Preparation](#preparation) · [Data Management](#management)

<a id="library"></a>

### Resource Library

[Papers](docs/papers.md) ([CCF A](docs/ccf-a.md)) · [Reports & Docs](docs/reports.md) · [Open Source](docs/projects.md) · [Datasets & Benchmarks](docs/benchmarks.md) · [Learning & Search](docs/resources.md)

Each of the 234 resources appears once. Code and benchmarks sit under the papers that introduce them. Follow a technical tag to find related work across sections.

<a id="understanding"></a>

## <img src="assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> Data Understanding & Grounding

[Data Discovery & Linking](#tag-data-discovery) · [Context Engineering & Knowledge Retrieval](#tag-context-engineering) · [Business Semantic Modeling](#tag-semantic-layer)

<a id="tag-data-discovery"></a>
<a id="tag-schema-linking"></a>
<a id="tag-value-linking"></a>

### Data Discovery & Linking

Which sources and tables are relevant, and how do concepts and entities map to columns and stored values?

Technical tags · [Data Discovery & Source Retrieval](docs/topics/understanding.md#data-discovery) · [Schema Linking](docs/topics/understanding.md#schema-linking) · [Entity & Value Linking](docs/topics/understanding.md#value-linking)

- [QueryGPT](docs/reports.md#i24) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Narrows retrieval by business intent and asks users to confirm tables before writing SQL. <sub>[Uber](https://www.uber.com/us/en/blog/query-gpt/)</sub>
- [LlamaIndex](docs/projects.md#o09) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Finds relevant tables and uses entities from SQL results to search documents. <sub>[GitHub](https://github.com/run-llama/llama_index)</sub>
- [Schema GNN](docs/papers.md#p04) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Encodes tables, columns and key relationships with a graph neural network to generate SQL for unseen databases. <sub>[ACL&nbsp;2019](https://aclanthology.org/P19-1448/)</sub>
- [RAT-SQL](docs/papers.md#p05) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Links question words to columns and values while encoding key relationships. <sub>[ACL&nbsp;2020](https://aclanthology.org/2020.acl-main.677/)</sub>
- [LinkAlign](docs/papers.md#p16) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses multi-round retrieval, irrelevant-information filtering and schema extraction to identify the relevant database, tables and columns. <sub>[EMNLP&nbsp;2025](https://aclanthology.org/2025.emnlp-main.51/)</sub>
  - [LinkAlign](docs/projects.md#o15) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Refines questions through repeated retrieval to select a database, tables and columns for SQL generation. <sub>[GitHub](https://github.com/Satissss/LinkAlign)</sub>
- [DSR-SQL](docs/papers.md#p18) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Generates SQL from pruned and full schemas, then refines and merges candidates using execution feedback to recover missed schema elements. <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1688/)</sub>
- [DRAG](docs/papers.md#p24) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Introduces BIRD-Ent and Spider-Ent and retrieves schema and scattered business knowledge separately before SQL generation. <sub>[Findings of EMNLP&nbsp;2026](https://aclanthology.org/2026.findings-emnlp.1971/)</sub>
  - [BIRD-Ent](docs/benchmarks.md#b09) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests retrieval of relevant tables and business rules across a larger schema and multiple documents. <sub>[Source](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)</sub>
  - [Spider-Ent](docs/benchmarks.md#b10) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests field selection among similar tables with hierarchical names, abbreviations and redundant columns. <sub>[Source](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)</sub>
- [CHESS](docs/papers.md#p55) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Coordinates four specialized agents for value and metadata retrieval, schema pruning, candidate generation and natural-language unit testing. <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2405.16755)</sub>
- [Chorus](docs/papers.md#p112) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses table samples and ontology constraints to classify tables, annotate columns and predict join keys. <sub>[PVLDB&nbsp;2024](https://www.vldb.org/pvldb/vol17/p2104-kayali.pdf)</sub>
- [VLD-Bench](docs/papers.md#p19) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compares value-linking methods and tests whether they match stored values across 18 types of linguistic discrepancies in VLD-Bench. <sub>[PACMMOD (SIGMOD)&nbsp;2026](https://doi.org/10.1145/3802029)</sub>
  - [VLD-Bench](docs/benchmarks.md#b11) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests how systems match misspellings and paraphrases in questions to stored database values. <sub>[GitHub](https://github.com/athenarc/experimental-analysis-of-value-linking)</sub>
- [FLINT](docs/papers.md#p20) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Resolves opaque financial IDs and complex joins through reference-table lookup, query-template retrieval and foreign-key traversal. <sub>[EMNLP Industry&nbsp;2026](https://aclanthology.org/2026.emnlp-industry.42/)</sub>
- [DIVER](docs/papers.md#p87) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Probes the database clause by clause to identify columns and stored values without expert hints. <sub>[SIGMOD&nbsp;2026](https://doi.org/10.1145/3786640)</sub>

<a id="tag-context-engineering"></a>

### Context Engineering & Knowledge Retrieval

How can an agent select and organize metadata, documentation and past queries for its current task? [Related work](docs/topics/understanding.md#context-engineering)

- [DAIL-SQL](docs/papers.md#p10) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Chooses examples by question similarity and SQL structure to keep prompts short. <sub>[PVLDB&nbsp;2024](https://doi.org/10.14778/3641204.3641221)</sub>
- [DCG-SQL](docs/papers.md#p17) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Retrieves examples whose questions connect to tables and columns in similar ways. <sub>[ACL&nbsp;2025](https://aclanthology.org/2025.acl-long.748/)</sub>
- [ADEPT-SQL](docs/papers.md#p21) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines domain terminology expansion, schema alignment and historical query retrieval to ground SQL generation by smaller open-source models. <sub>[ACL System Demonstrations&nbsp;2025](https://aclanthology.org/2025.acl-demo.27/)</sub>
- [LinkedIn Text-to-SQL](docs/papers.md#p22) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Builds a knowledge graph from enterprise metadata, query logs, documents and code to support context retrieval, SQL generation and repair. <sub>[AAE Workshop @ KDD&nbsp;2025](https://arxiv.org/abs/2507.14372)</sub>
- [EntSQL](docs/papers.md#p23) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates whether models can ground SQL generation in metric definitions and reporting rules found in long proprietary business documents. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.03363)</sub>
  - [EntSQL](docs/benchmarks.md#b12) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Requires agents to apply documented business rules to Chinese or English questions and submit query results as CSV files. <sub>[Source](https://huggingface.co/datasets/XuWave/Rethinking_Enterprise_Text_to_SQL)</sub>
- [KaggleDBQA](docs/papers.md#p127) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Preserves original Kaggle schemas to test how column descriptions and a few annotated examples help parsers generate SQL for unfamiliar databases. <sub>[ACL&nbsp;2021](https://aclanthology.org/2021.acl-long.176/)</sub>
- [Cortex Analyst Verified Queries](docs/reports.md#i01) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Stores reviewed question–SQL pairs and identifies which example informed a new answer. <sub>[Snowflake](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository)</sub>
- [Genie Agent](docs/reports.md#i02) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Configures synonyms, metric expressions and regression cases for recurring business questions. <sub>[Databricks](https://docs.databricks.com/aws/en/genie-agents/best-practices)</sub>
- [BigQuery Conversational Analytics](docs/reports.md#i03) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Combines prejoined views, glossaries and verified queries to keep metric definitions consistent. <sub>[Google Cloud](https://docs.cloud.google.com/bigquery/docs/conversational-analytics)</sub>
- [Select AI](docs/reports.md#i08) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Exposes key metadata and encodes recurring joins and formulas in database views. <sub>[Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html)</sub>
- [DataHub Analytics Agent](docs/reports.md#i22) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Checks business definitions, ownership and data freshness before generating SQL. <sub>[DataHub](https://datahub.com/blog/datahub-analytics-agent/)</sub>
- [Open Source Analytics Agents](docs/reports.md#i23) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Starts with one frequent question and tests rule changes against reference SQL. <sub>[nao](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/)</sub>
- [DataHub Analytics Agent](docs/projects.md#o21) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Proposes catalog updates from corrections made during an analytics conversation. <sub>[GitHub](https://github.com/datahub-project/analytics-agent)</sub>

<a id="tag-semantic-layer"></a>
<a id="tag-ontology"></a>

### Business Semantic Modeling

How can tools share definitions of entities, metrics and relationships to produce consistent results?

Technical tags · [Business Semantics & Semantic Layers](docs/topics/understanding.md#semantic-layer) · [Knowledge Graphs & Ontologies](docs/topics/understanding.md#ontology)

- [Looker Conversational Analytics](docs/reports.md#i04) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Maps business terms to LookML dimensions and measures and clarifies ambiguous values. <sub>[Google Cloud](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview)</sub>
- [Google Data Cloud](docs/reports.md#i20) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Connects metrics to source tables and join paths and tracks agent configurations across environments. <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud)</sub>
- [WrenAI](docs/projects.md#o02) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Defines metrics and relationships in MDL and compiles logical SQL for the target database. <sub>[GitHub](https://github.com/Canner/WrenAI)</sub>
- [Cube](docs/projects.md#o12) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Shares metrics, joins and access rules across BI tools and agents. <sub>[GitHub](https://github.com/cube-js/cube)</sub>
- [Semantic Model Generator](docs/projects.md#o35) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Drafts semantic models from Snowflake tables and views, a task now handled by Snowsight. <sub>[GitHub](https://github.com/Snowflake-Labs/semantic-model-generator)</sub>
- [Agent-OM](docs/papers.md#p117) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines names, meanings and relations to match classes and properties in both directions across ontologies. <sub>[PVLDB&nbsp;2024](https://www.vldb.org/pvldb/vol18/p516-qiang.pdf)</sub>
- [Fabric Ontology](docs/reports.md#i06) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Resolves business entities to data sources and traces incorrect mappings through run history. <sub>[Microsoft](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources)</sub>
- [AIP Analyst](docs/reports.md#i07) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Follows relationships between business objects and aggregates the resulting sets. <sub>[Palantir](https://www.palantir.com/docs/foundry/aip-analyst/capabilities)</sub>

[Full topic index](docs/topics/understanding.md) · [↑ Back to contents](#top)

<a id="query-generation"></a>

## <img src="assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> Query Generation & Reasoning

[SQL Generation & Complex Query Reasoning](#tag-text-to-sql) · [Table Understanding & Reasoning](#tag-table-reasoning) · [Query Representation & Compilation](#tag-query-compilation) · [Model Training & Data Construction](#tag-model-training)

<a id="tag-text-to-sql"></a>
<a id="tag-complex-sql"></a>
<a id="tag-candidate-search"></a>

### SQL Generation & Complex Query Reasoning

How can a model decompose a request, generate valid SQL and select the right query among alternatives?

Technical tags · [SQL Generation & Constrained Decoding](docs/topics/query-generation.md#text-to-sql) · [Complex Query Decomposition & Construction](docs/topics/query-generation.md#complex-sql) · [Query Search & Candidate Selection](docs/topics/query-generation.md#candidate-search)

- [Seq2SQL](docs/papers.md#p01) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Predicts the aggregation, target column and filters separately, using SQL execution feedback to learn filter generation. <sub>[arXiv&nbsp;2017](https://arxiv.org/abs/1709.00103)</sub>
  - [WikiSQL](docs/benchmarks.md#b01) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Compares SQL structure and execution results for questions about a single table. <sub>[GitHub](https://github.com/salesforce/WikiSQL)</sub>
- [PICARD](docs/papers.md#p06) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Rejects invalid SQL tokens during generation by parsing each partial query. <sub>[EMNLP&nbsp;2021](https://aclanthology.org/2021.emnlp-main.779/)</sub>
- [RESDSQL](docs/papers.md#p07) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Ranks schema elements and drafts a query skeleton before filling in SQL. <sub>[AAAI&nbsp;2023](https://arxiv.org/abs/2302.05965)</sub>
- [BIRD](docs/papers.md#p08) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Measures accuracy and runtime on large databases with messy values and domain-specific rules. <sub>[NeurIPS&nbsp;2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html)</sub>
  - [BIRD](docs/benchmarks.md#b04) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests SQL generation over inconsistent values with and without external knowledge. <sub>[Source](https://bird-bench.github.io/)</sub>
- [Dataherald](docs/projects.md#o04) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Retrieves table descriptions and sample queries, then revises SQL after trial runs. <sub>[GitHub](https://github.com/Dataherald/dataherald)</sub>
- [Vanna (archived)](docs/projects.md#o05) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Checks tool access by user group and exposes result previews and CSV files for plotting. <sub>[GitHub](https://github.com/vanna-ai/vanna)</sub>
- [SQLBot](docs/projects.md#o23) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Resolves follow-up questions and matches business terms to tables and example queries. <sub>[GitHub](https://github.com/dataease/SQLBot)</sub>
- [Spider](docs/papers.md#p02) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests joins and nested queries on databases held out from training. <sub>[EMNLP&nbsp;2018](https://aclanthology.org/D18-1425/)</sub>
  - [Spider](docs/benchmarks.md#b02) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests joins and nested queries on databases unseen during training. <sub>[GitHub](https://github.com/taoyds/spider)</sub>
- [Spider 2.0](docs/papers.md#p13) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests enterprise SQL workflows that require project code, dialect documentation and repeated queries. <sub>[ICLR&nbsp;2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html)</sub>
  - [Spider 2.0](docs/benchmarks.md#b06) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests field selection, SQL dialect handling and query execution using enterprise databases, code and documentation. <sub>[Source](https://spider2-sql.github.io/)</sub>
- [SGU-SQL](docs/papers.md#p26) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Aligns question and schema graphs to break complex SQL into smaller tasks. <sub>[ICML&nbsp;2025](https://proceedings.mlr.press/v267/zhang25k.html)</sub>
- [DevRev NL2SQL](docs/papers.md#p75) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Introduces a nested enterprise-schema benchmark and a cost-aware single-generation agent using on-demand metadata, join and grain checks, and error repair. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2609.04641)</sub>
  - [DevRev NL2SQL](docs/benchmarks.md#b20) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests nested SQL generation on questions requiring array expansion and multi-hop joins. <sub>[Source](https://arxiv.org/abs/2609.04641)</sub>
- [DIN-SQL](docs/papers.md#p93) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Chooses demonstrations and decomposition steps by query complexity before asking the model to correct its SQL. <sub>[NeurIPS&nbsp;2023](https://papers.neurips.cc/paper_files/paper/2023/hash/72223cc66f63ca1aa59edaec1b3670e6-Abstract-Conference.html)</sub>
- [Alpha-SQL](docs/papers.md#p25) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses Monte Carlo tree search to explore SQL construction paths and scores candidates using execution results without fine-tuning. <sub>[ICML&nbsp;2025](https://proceedings.mlr.press/v267/li25dt.html)</sub>
- [JudgeSQL](docs/papers.md#p50) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Groups SQL candidates by execution result and combines pairwise judge preferences with group size in a weighted tournament. <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1880/)</sub>
- [CHASE-SQL](docs/papers.md#p88) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Generates SQL through three reasoning strategies, repairs execution errors and compares candidates in pairs. <sub>[ICLR&nbsp;2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/974ff7b5bf08dbf9400b5d599a39c77f-Abstract-Conference.html)</sub>
- [DPC](docs/papers.md#p89) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests competing SQL queries on a small synthetic database and checks their outputs against a Python solution. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.313/)</sub>
- [LEAF-SQL](docs/papers.md#p114) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Searches SQL skeletons at multiple levels of detail and votes over the resulting query outputs. <sub>[ICDE&nbsp;2026](https://doi.org/10.1109/ICDE65706.2026.00181)</sub>
- [XiYan-SQL](docs/projects.md#o03) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Generates SQL through multiple paths and ranks candidates after execution-based repairs. <sub>[GitHub](https://github.com/XGenerationLab/XiYan-SQL)</sub>

<a id="tag-table-reasoning"></a>

### Table Understanding & Reasoning

How can a model interpret table structure and reason across rows and columns? [Related work](docs/topics/query-generation.md#table-reasoning)

- [StructGPT](docs/papers.md#p09) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Reads selected parts of graphs, tables or databases to decide what evidence to fetch next. <sub>[EMNLP&nbsp;2023](https://aclanthology.org/2023.emnlp-main.574/)</sub>
- [TAG](docs/papers.md#p12) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines database operations with language reasoning to answer questions over text and structured fields. <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2408.14717)</sub>
- [ReAcTable](docs/papers.md#p46) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Chooses SQL or Python based on intermediate tables, transforming data iteratively to answer table questions. <sub>[PVLDB&nbsp;2024](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf)</sub>
- [ST-Raptor](docs/papers.md#p92) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Represents complex table layouts as trees and checks answers against the cells used to derive them. <sub>[SIGMOD&nbsp;2026](https://doi.org/10.1145/3769829)</sub>
- [Chain-of-Table](docs/papers.md#p98) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses the table produced at each step to decide which operation to apply next. <sub>[ICLR&nbsp;2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/f53fd88a4340063ecd258c0ae9948b40-Abstract-Conference.html)</sub>
- [OpenTab](docs/papers.md#p113) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Retrieves candidate tables and runs SQL at several levels of complexity to answer questions or verify claims. <sub>[ICLR&nbsp;2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/055ff1d86ca33e84c744cf8cca65ec8f-Abstract-Conference.html)</sub>
- [MultiHiertt](docs/papers.md#p118) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests whether models can locate evidence across hierarchical tables and prose in financial reports and use it for multi-step numerical reasoning. <sub>[ACL&nbsp;2022](https://aclanthology.org/2022.acl-long.454/)</sub>

<a id="tag-query-compilation"></a>

### Query Representation & Compilation

How can an engine translate an intermediate representation, semantic operator or SQL dialect into an executable query? [Related work](docs/topics/query-generation.md#query-compilation)

- [QBridge](docs/papers.md#p27) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Rewrites questions into a SQL-aligned Gold Query representation and refines queries using execution and semantic feedback. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.402/)</sub>
- [LOTUS](docs/papers.md#p45) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Adds natural-language criteria to semantic operators such as filters, joins and aggregations, optimizing cost under operator-level statistical accuracy guarantees. <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf)</sub>
- [QUVI](docs/papers.md#p53) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Lets an agent express intent as semantic model queries (SMQs), compiles them deterministically into dialect-specific SQL, and supports further composition and execution. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.31041)</sub>
- [PARROT](docs/papers.md#p72) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Checks that translated SQL runs on the target system and preserves results. <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2509.23338)</sub>
  - [PARROT](docs/benchmarks.md#b23) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Checks both execution and result agreement when translating SQL between dialects. <sub>[GitHub](https://github.com/OpenDataBox/PARROT)</sub>
- [Palimpzest](docs/papers.md#p100) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compiles declarative queries over text and images into execution plans chosen for cost, runtime and quality. <sub>[CIDR&nbsp;2025](https://www.vldb.org/cidrdb/papers/2025/p12-liu.pdf)</sub>
- [QUEST](docs/papers.md#p119) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Retrieves passages for each attribute and orders filters per document using extraction costs and estimated pass rates. <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p4560-chai.pdf)</sub>
- [MetricFlow](docs/projects.md#o11) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Plans joins and aggregations from requested metrics, dimensions and date ranges. <sub>[GitHub](https://github.com/dbt-labs/metricflow)</sub>

<a id="tag-model-training"></a>

### Model Training & Data Construction

How can examples, preferences and execution feedback be used to train query models? [Related work](docs/topics/query-generation.md#model-training)

- [OmniSQL](docs/papers.md#p38) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Synthesizes 2.5 million database, question, SQL and reasoning examples to train open-source OmniSQL models. <sub>[PVLDB&nbsp;2025](https://doi.org/10.14778/3749646.3749723)</sub>
- [OpenSQL](docs/papers.md#p39) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Expands limited question–SQL pairs into intermediate supervision for schema linking, query reasoning and candidate selection. <sub>[PVLDB&nbsp;2026](https://doi.org/10.14778/3801059.3801074)</sub>
- [STaR-SQL](docs/papers.md#p40) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains a generator on successful reasoning traces and a verifier on both successes and failures. <sub>[ACL&nbsp;2025](https://aclanthology.org/2025.acl-long.1187/)</sub>
- [CAPER](docs/papers.md#p65) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Learns to flag faulty SQL clauses and score intermediate generation steps. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.03327)</sub>
- [BIRD-RL](docs/papers.md#p67) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines trajectory-isolated database reuse with staged reinforcement learning for multi-turn SQL debugging and generation in stateful environments. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2610.29426)</sub>
- [MSI-SQL](docs/papers.md#p73) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Iteratively generates and verifies training examples, anchors reasoning with masked SQL completion, and selects queries through mask-augmented consistency. <sub>[Findings of EMNLP&nbsp;2026](https://aclanthology.org/2026.findings-emnlp.2390/)</sub>
- [TSSDA](docs/papers.md#p81) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Autonomously generates diverse time-series question–SQL pairs under syntactic and semantic constraints to build the TERN benchmark. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.02132)</sub>
  - [TERN](docs/benchmarks.md#b17) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Checks whether generated queries run and return the expected results on industrial time-series databases. <sub>[GitHub](https://github.com/chris265100/TSSDA)</sub>
- [YORO](docs/papers.md#p95) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains database-specific models on synthetic examples so inference can omit the database schema. <sub>[NAACL&nbsp;2025](https://aclanthology.org/2025.naacl-long.94/)</sub>
- [CodeS](docs/papers.md#p96) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Continues pretraining on SQL and adapts to new domains by generating examples from both questions and query templates. <sub>[SIGMOD&nbsp;2024](https://doi.org/10.1145/3654930)</sub>
- [SQL-R1](docs/papers.md#p97) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains SQL generators with rewards for executable queries and correct database results. <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/file/ff00aae6ce2b5e519ca4cf769f0c4a47-Paper-Conference.pdf)</sub>
- [ROUTE](docs/papers.md#p129) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Jointly trains schema linking, SQL generation, correction and completion, then uses the table count to decide when to rewrite a query suffix. <sub>[ICLR&nbsp;2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/212b143b5a5d6b88feb0fb1441b9756e-Abstract-Conference.html)</sub>
- [SQLCoder](docs/projects.md#o06) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Generates SQL from a question and database schema using Defog’s specialized models. <sub>[GitHub](https://github.com/defog-ai/sqlcoder)</sub>

[Full topic index](docs/topics/query-generation.md) · [↑ Back to contents](#top)

<a id="agentic-analytics"></a>

## <img src="assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> Agentic Execution & Analytics

[Task Planning & Agent Orchestration](#tag-orchestration) · [Tool Use & Interactive Exploration](#tag-exploration) · [Memory, Skills & Continual Learning](#tag-memory) · [Data Analytics & Agentic BI](#tag-analytics) · [Automated Data Science](#tag-data-science)

<a id="tag-orchestration"></a>

### Task Planning & Agent Orchestration

How does an agent break down a goal, delegate work and choose its next action? [Related work](docs/topics/agentic-analytics.md#orchestration)

- [MARS-SQL](docs/papers.md#p31) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Separates schema grounding, generation and validation into three agents, training the generation agent with multi-turn reinforcement learning and execution feedback. <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/yang26dh.html)</sub>
  - [MARS-SQL](docs/projects.md#o16) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Trains models to adjust SQL based on the results of exploratory queries. <sub>[GitHub](https://github.com/YangHaolin0526/MARS-SQL)</sub>
- [SquRL](docs/papers.md#p32) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses reinforcement learning to construct Text-to-SQL workflows dynamically for each question instead of relying on one fixed pipeline. <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/wang26eg.html)</sub>
- [PASCAL](docs/papers.md#p33) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Weighs the cost of inspecting tables, reading documents and asking for clarification. <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.465/)</sub>
- [MAC-SQL](docs/papers.md#p56) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Splits complex questions into subqueries and revises the assembled SQL using SQLite feedback. <sub>[COLING&nbsp;2025](https://aclanthology.org/2025.coling-main.36/)</sub>
- [Rethinking Decomposition](docs/papers.md#p64) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compares direct generation and decomposition under controlled conditions and finds no statistically significant accuracy gain from decomposition in the pilot study. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.38183)</sub>
- [KramaBench](docs/papers.md#p120) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests whether agents can turn raw data lakes into answers by scoring final results, pipeline design and individual steps separately. <sub>[ICLR&nbsp;2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/e7132f7446c0d61726c523a1af7a6a74-Abstract-Conference.html)</sub>
- [Building Effective Agents](docs/reports.md#i26) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Explains when to let an agent choose the next step and when to use a fixed workflow. <sub>[Anthropic](https://www.anthropic.com/engineering/building-effective-agents)</sub>
- [SquRL](docs/projects.md#o27) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Trains a small model to assemble SQL workflows from parsing, generation and optimization components. <sub>[GitHub](https://github.com/Satissss/SquRL)</sub>

<a id="tag-exploration"></a>
<a id="tag-interaction"></a>

### Tool Use & Interactive Exploration

When information is missing, how can agents probe the data, call tools or ask users for clarification?

Technical tags · [Tool Use & Data Exploration](docs/topics/agentic-analytics.md#exploration) · [Multi-turn Interaction & Clarification](docs/topics/agentic-analytics.md#interaction)

- [SDE-SQL](docs/papers.md#p28) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses self-driven SQL probes to learn database contents and refine queries without in-context question–SQL demonstrations. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.116/)</sub>
- [SQL-TRAIL](docs/papers.md#p29) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses multi-turn reinforcement learning to train database exploration and feedback-driven repair, adapting the turn budget to question difficulty. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1677/)</sub>
- [Holmes-SQL](docs/papers.md#p49) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses fictional investigations to test how agents collect and weigh evidence across queries. <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1267/)</sub>
- [ReFoRCE](docs/papers.md#p54) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compresses large schemas, generates and refines SQL candidates in parallel, and uses execution voting with further column exploration for ambiguous cases. <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2502.00675)</sub>
- [APEX-SQL](docs/papers.md#p76) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses logical plans to form data hypotheses, parallel profiling to verify columns and relationships, and exploration directives to generate and refine SQL. <sub>[KDD&nbsp;2026](https://doi.org/10.1145/3770855.3818075)</sub>
  - [APEX-SQL](docs/projects.md#o26) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Breaks questions into steps, probes candidate tables in parallel and revises SQL using observed values and errors. <sub>[GitHub](https://github.com/Tencent/APEX-SQL-Project)</sub>
- [PExA](docs/papers.md#p77) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Runs independent SQL probes in parallel before assembling the final query. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-short.48/)</sub>
- [CoDA-Bench](docs/papers.md#p125) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests whether coding agents can find relevant files among similar datasets and compute the correct answer, scoring each step separately. <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/zhang26ar.html)</sub>
- [Fabric Data Agent](docs/reports.md#i05) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Scopes data sources and routes questions to SQL examples or predefined DAX queries. <sub>[Microsoft](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)</sub>
- [LangChain SQLDatabaseToolkit](docs/projects.md#o10) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Provides tools to list tables, inspect schemas, check SQL and run queries. <sub>[GitHub](https://github.com/langchain-ai/langchain)</sub>
- [MCP Toolbox for Databases](docs/projects.md#o25) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Exposes shared database connections and parameterized queries as tools for agents. <sub>[GitHub](https://github.com/googleapis/mcp-toolbox)</sub>
- [CoSQL](docs/papers.md#p03) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates intent recognition, SQL generation and result explanation in multi-turn dialogues where SQL experts clarify user requests. <sub>[EMNLP-IJCNLP&nbsp;2019](https://aclanthology.org/D19-1204/)</sub>
  - [CoSQL](docs/benchmarks.md#b03) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Scores conversational SQL generation by individual turn and complete dialogue. <sub>[Source](https://yale-lily.github.io/cosql)</sub>
- [BIRD-INTERACT](docs/papers.md#p14) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates exploration, clarification and CRUD tasks in an interactive database environment with a knowledge base and simulated users. <sub>[ICLR&nbsp;2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html)</sub>
  - [BIRD-INTERACT](docs/benchmarks.md#b07) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Lets agents clarify requests with a simulated user before checking query results and database operations. <sub>[Source](https://bird-interact.github.io/)</sub>
- [MTSQL-R1](docs/papers.md#p30) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains agents to iteratively generate, execute and refine SQL while using persistent dialogue memory to verify cross-turn coherence. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1563/)</sub>
- [ABISS](docs/papers.md#p82) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses dynamic simulated users to evaluate whether agents recognize ambiguity or unanswerability and choose to clarify, generate SQL or explain why they cannot answer. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.23340)</sub>
  - [ABISS](docs/benchmarks.md#b16) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Allows clarification and checks both SQL results and explanations for unanswerable questions. <sub>[GitHub](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction)</sub>
- [CoTA](docs/papers.md#p91) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests whether agents can carry out multi-turn table analysis with actions and private libraries. <sub>[ICML&nbsp;2025](https://proceedings.mlr.press/v267/li25aj.html)</sub>
- [BIRD-INTERACT](docs/projects.md#o14) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Supports scripted dialogue and autonomous exploration with persistent database changes. <sub>[GitHub](https://github.com/bird-bench/BIRD-Interact)</sub>

<a id="tag-memory"></a>

### Memory, Skills & Continual Learning

How can an agent retain and reuse successful strategies, tool calls and user corrections? [Related work](docs/topics/agentic-analytics.md#memory)

- [MERIT](docs/papers.md#p41) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Learns two memory retrieval policies with reinforcement learning: one for task-level strategies and another for turn-level experience. <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1986/)</sub>
  - [MERIT](docs/projects.md#o29) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Retrieves past strategies and individual tool calls separately to guide multi-turn SQL generation. <sub>[GitHub](https://github.com/YiboWANG214/MERIT)</sub>
- [AgentSM](docs/papers.md#p42) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Encodes prior exploration, execution and verification traces as reusable structured programs to reduce repeated database interactions. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2601.15709)</sub>
- [FDABench2](docs/papers.md#p58) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates procedural reuse, data-space understanding and adaptation to data or business-definition changes across sustained workloads. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.16865)</sub>
  - [FDABench2](docs/benchmarks.md#b13) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests whether agents reuse analytical procedures and adapt to changing rules across requests. <sub>[GitHub](https://github.com/fdabench/FDABench2)</sub>
- [Memo-SQL](docs/papers.md#p106) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Retrieves past SQL errors and fixes by matching both the question and query structure to refine new candidates. <sub>[Findings of ACL&nbsp;2026](https://aclanthology.org/2026.findings-acl.253/)</sub>
- [EvoDS](docs/papers.md#p124) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Turns repeatedly validated code into reusable skills and trains a manager to decide when to summarize execution history. <sub>[KDD&nbsp;2026](https://doi.org/10.1145/3770855.3818002)</sub>

<a id="tag-analytics"></a>
<a id="tag-multi-source"></a>

### Data Analytics & Agentic BI

How can agents combine databases, files and documents to calculate metrics, explain changes and produce charts or reports?

Technical tags · [Business Analytics & Visualization](docs/topics/agentic-analytics.md#analytics) · [Multi-source & Hybrid Data Analytics](docs/topics/agentic-analytics.md#multi-source)

- [InfiAgent-DABench](docs/papers.md#p11) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates end-to-end CSV analysis in an executable environment, using standardized answer formats for automatic scoring. <sub>[ICML&nbsp;2024](https://proceedings.mlr.press/v235/hu24s.html)</sub>
  - [InfiAgent-DABench](docs/benchmarks.md#b05) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Checks each answer from a Python analysis of CSV files against a reference. <sub>[GitHub](https://github.com/InfiAgent/InfiAgent)</sub>
- [DataLab](docs/papers.md#p51) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Unifies data preparation, querying and visualization in an editable notebook, with enterprise knowledge and inter-agent information sharing. <sub>[ICDE&nbsp;2025](https://doi.org/10.1109/ICDE65448.2025.00326)</sub>
- [Analytic Agent](docs/papers.md#p52) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Answers metric questions through existing analytics APIs within the caller’s permissions. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2605.21027)</sub>
- [QwenPaw-Data](docs/papers.md#p74) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Organizes evidence with DataBridge, expert methods with Skill-Hub and execution with Host, continuously feeding analysis traces and feedback into reusable assets. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.11019)</sub>
- [Argo-Bench](docs/papers.md#p80) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Simulates an enterprise delivery platform and warehouse to evaluate predictions, analyses and budget decisions against hidden states and simulated outcomes. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2610.02122)</sub>
  - [Argo-Bench](docs/benchmarks.md#b18) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Grades operational decisions, forecasts and dashboard data for a simulated delivery platform. <sub>[GitHub](https://github.com/TextQLLabs/Argo-Bench)</sub>
- [SiriusBI](docs/papers.md#p107) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Clarifies follow-up questions with business context, generates SQL and runs analysis tools on the results. <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p4860-xie.pdf)</sub>
- [TiInsight](docs/papers.md#p108) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Builds column, table and database summaries to clarify questions, generate SQL and visualize results. <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p5086-zhu.pdf)</sub>
- [InsightBench](docs/papers.md#p109) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Plants trends in synthetic business tables to test whether agents can ask follow-up questions, discover patterns and summarize findings. <sub>[ICLR&nbsp;2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/0dfe31d6e703e138d46a7d2fced38b7c-Abstract-Conference.html)</sub>
- [nvAgent](docs/papers.md#p121) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Three agents filter database schemas, plan a visualization query and revise it using execution errors before rendering the chart. <sub>[ACL&nbsp;2025](https://aclanthology.org/2025.acl-long.960/)</sub>
- [DataMind](docs/papers.md#p123) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Composes multi-step questions over spreadsheets and databases, filters execution traces, and trains agents by shifting weight from imitation to reinforcement learning. <sub>[ICLR&nbsp;2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/193cfa5ed44972ebcdac6d8516535b9c-Abstract-Conference.html)</sub>
- [OpenAI Data Agent](docs/reports.md#i11) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Traces table creation code to distinguish similar schemas with different populations. <sub>[OpenAI](https://openai.com/index/inside-our-in-house-data-agent/)</sub>
- [Claude Tag](docs/reports.md#i12) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Uses team instructions and incident history to explain metric changes in Slack. <sub>[Anthropic](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)</sub>
- [Vera](docs/reports.md#i15) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Uses questions reviewed by business owners to test table selection and metric definitions. <sub>[DoorDash&nbsp;2026-09-16](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)</sub>
- [ChatGPT Work](docs/reports.md#i21) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Turns follow-up questions about metrics into editable dashboards backed by connected company data. <sub>[OpenAI](https://openai.com/index/put-data-to-work/)</sub>
- [DB-GPT](docs/projects.md#o01) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Combines versioned metrics with reusable workflows and keeps SQL and results for review. <sub>[GitHub](https://github.com/eosphoros-ai/DB-GPT)</sub>
- [PandasAI](docs/projects.md#o07) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Queries dataframes and creates charts with DuckDB and Python. <sub>[GitHub](https://github.com/Sinaptik-AI/pandas-ai)</sub>
- [Datus Agent](docs/projects.md#o19) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Matches questions to known metrics and reports when the available definitions are insufficient. <sub>[GitHub](https://github.com/Datus-ai/Datus-agent)</sub>
- [nao](docs/projects.md#o20) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Joins warehouse results with local files in DuckDB and builds shareable reports. <sub>[GitHub](https://github.com/getnao/nao)</sub>
- [Lightdash](docs/projects.md#o24) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Shares metric definitions between dashboards and analytics agents through dbt or YAML. <sub>[GitHub](https://github.com/lightdash/lightdash)</sub>
- [Data Formulator](docs/projects.md#o34) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Branches from earlier analysis steps to compare transformations and charts side by side. <sub>[GitHub](https://github.com/microsoft/data-formulator)</sub>
- [DABstep](docs/benchmarks.md#b25) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests whether agents can calculate fees and fraud rates from synthetic payment records, pricing rules and manuals. <sub>[Source](https://huggingface.co/blog/dabstep)</sub>
- [Data Agent Benchmark](docs/papers.md#p15) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates whether agents can integrate fragmented, inconsistent data across heterogeneous databases and text to produce complete answers. <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1872/)</sub>
  - [DataAgentBench](docs/projects.md#o30) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Combines read-only queries and Python for cross-database analysis and checks answers with task-specific validators. <sub>[GitHub](https://github.com/ucbepic/DataAgentBench)</sub>
  - [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests whether agents can reconcile keys across databases, extract facts from text and apply business rules. <sub>[GitHub](https://github.com/ucbepic/DataAgentBench)</sub>
- [UniDataBench](docs/papers.md#p78) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates multi-source insight discovery using data synthesized from industry reports, and introduces ReActInsight for linkage discovery, goal decomposition and code repair. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1556/)</sub>
  - [UniDataBench](docs/benchmarks.md#b21) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Scores findings from synthetic business data by matching them to reference insights. <sub>[Source](https://aclanthology.org/2026.acl-long.1556/)</sub>
- [DataSpace](docs/papers.md#p79) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Requires agents to assemble a complete CSV from databases, files, documents and video. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2608.03451)</sub>
  - [DataSpace](docs/projects.md#o31) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Aligns CSV columns by type, unit and precision before comparing rows and duplicate counts. <sub>[GitHub](https://github.com/HKUSTDial/DataSpace)</sub>
  - [DataSpace](docs/benchmarks.md#b19) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Checks complete CSV tables assembled from databases and files, including duplicate row counts. <sub>[Source](https://huggingface.co/datasets/HKUSTDial/DataSpace)</sub>
- [MindsHub](docs/projects.md#o08) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Pushes operations to source databases and joins intermediate results locally. <sub>[GitHub](https://github.com/mindsdb/mindshub)</sub>
- [DataFoundry](docs/projects.md#o18) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Branches an analysis at checkpoints and supports follow-ups on selected result cells. <sub>[GitHub](https://github.com/datagallery-ai/DataAgent)</sub>

<a id="tag-data-science"></a>

### Automated Data Science

How can agents automate statistical analysis, feature engineering, model training and experiments? [Related work](docs/topics/agentic-analytics.md#data-science)

- [DA-Code](docs/papers.md#p85) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates data wrangling, visualization and modeling through the artifacts agents produce. <sub>[EMNLP&nbsp;2024](https://aclanthology.org/2024.emnlp-main.748/)</sub>
  - [DA-Code](docs/benchmarks.md#b24) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Grades tables, plots and predictions from sandboxed data preparation, exploration and modeling tasks. <sub>[GitHub](https://github.com/yiyihum/da-code)</sub>
- [DSAgentBench](docs/papers.md#p86) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests end-to-end data science through desktop editors, notebooks, browsers and terminals. <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.107/)</sub>
  - [DSAgentBench](docs/benchmarks.md#b26) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Scores files, numerical results and model performance from data science tasks on an Ubuntu desktop. <sub>[GitHub](https://github.com/vis-nlp/DSAgentBench)</sub>
- [DS-Agent](docs/papers.md#p101) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Revises experiments using Kaggle cases and execution feedback, then adapts successful solutions to new tasks. <sub>[ICML&nbsp;2024](https://proceedings.mlr.press/v235/guo24b.html)</sub>
- [AutoML-Agent](docs/papers.md#p102) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Splits a modeling request across data, model and coding agents and checks the resulting pipeline against user constraints. <sub>[ICML&nbsp;2025](https://proceedings.mlr.press/v267/trirat25a.html)</sub>
- [DSBench](docs/papers.md#p103) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Evaluates data agents on ModelOff analysis questions and end-to-end Kaggle modeling competitions. <sub>[ICLR&nbsp;2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/50e9ad960ae78b741a6b4fea533f2eaf-Abstract-Conference.html)</sub>
- [DeepAnalyze](docs/papers.md#p122) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains a model to read tables, reason and code before teaching it to adapt its analysis to execution feedback and produce reports. <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/zhang26aq.html)</sub>
  - [DeepAnalyze](docs/projects.md#o22) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Runs iterative Python analyses across CSV and Excel files, from preparation to modeling. <sub>[GitHub](https://github.com/ruc-datalab/DeepAnalyze)</sub>
- [Data Agent Kit](docs/reports.md#i17) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Turns a fraud analysis notebook into a daily pipeline for reviewing transactions. <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit)</sub>

[Full topic index](docs/topics/agentic-analytics.md) · [↑ Back to contents](#top)

<a id="reliability"></a>

## <img src="assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> Trustworthiness, Security & Evaluation

[Verification & Error Repair](#tag-verification) · [Uncertainty & Risk Control](#tag-uncertainty) · [Security, Privacy & Data Governance](#tag-governance) · [System Evaluation & Runtime Optimization](#tag-evaluation)

<a id="tag-verification"></a>
<a id="tag-debugging"></a>

### Verification & Error Repair

Does the result answer the original question, and how can an agent locate an error and verify its fix?

Technical tags · [Query & Result Verification](docs/topics/reliability.md#verification) · [Error Diagnosis & Repair](docs/topics/reliability.md#debugging)

- [PV-SQL](docs/papers.md#p34) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Probes the database to clarify columns and values, then iteratively checks and refines SQL against a rule-derived checklist. <sub>[Findings of ACL&nbsp;2026](https://aclanthology.org/2026.findings-acl.1286/)</sub>
- [GBV-SQL](docs/papers.md#p35) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Translates SQL back into words to check that it answers the original question. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.837/)</sub>
- [ByteDance Data Agent](docs/papers.md#p59) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses evidence, plan and outcome contracts for big-data diagnosis and analytics, with Pacta and deterministic compilation for semantically constrained SQL. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.10222)</sub>
- [DeepEye-SQL](docs/papers.md#p94) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Checks competing SQL drafts for errors and uses execution results and confidence to select a query. <sub>[SIGMOD&nbsp;2026](https://doi.org/10.1145/3802035)</sub>
- [SpotIt](docs/papers.md#p111) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Searches for database instances that distinguish predicted SQL from a reference query even when their original results match. <sub>[ICLR&nbsp;2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/70e692da44c19710386648694e2b899b-Abstract-Conference.html)</sub>
- [CycleSQL](docs/papers.md#p115) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Traces results to source records and uses explanations to check candidate SQL against the question. <sub>[ICDE&nbsp;2025](https://ieeexplore.ieee.org/document/11113103)</sub>
- [Table-Critic](docs/papers.md#p131) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Locates the first error in a table reasoning chain, regenerates the remaining steps and stores reusable critique templates. <sub>[ACL&nbsp;2025](https://aclanthology.org/2025.acl-long.853/)</sub>
- [DiagSQL](docs/papers.md#p66) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Trains a SQL diagnostic validator with segmented rewards and error co-occurrence signals to provide targeted feedback and reduce reinforcement of incorrect reasoning. <sub>[NeurIPS&nbsp;2026](https://neurips.cc/virtual/2026/poster/155455)</sub>
  - [DiagSQL](docs/projects.md#o36) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Diagnoses SQL semantic errors from schemas and execution feedback and explains what to revise. <sub>[GitHub](https://github.com/MrBlankness/DiagSQL)</sub>
- [SQLens](docs/papers.md#p70) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines database and LLM error signals to detect semantically incorrect SQL clauses and guide iterative correction. <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html)</sub>
- [SWE-SQL](docs/papers.md#p71) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Introduces BIRD-CRITIC for test-based repair of real SQL issues and a training environment for SQL debugging agents. <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html)</sub>
  - [BIRD-CRITIC](docs/benchmarks.md#b22) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests SQL repairs against expected results, database changes or query plans. <sub>[GitHub](https://github.com/bird-bench/BIRD-CRITIC-1)</sub>
- [ErrorLLM](docs/papers.md#p116) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines static checks with learned error labels to locate and repair faulty SQL clauses. <sub>[KDD&nbsp;2026](https://doi.org/10.1145/3770855.3818164)</sub>
- [SHARE](docs/papers.md#p130) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Decomposes SQL into actions and uses small models to fix schema links and query logic before the original model revises the query. <sub>[ACL&nbsp;2025](https://aclanthology.org/2025.acl-long.552/)</sub>

<a id="tag-uncertainty"></a>

### Uncertainty & Risk Control

How can an agent assess uncertainty and decide whether to gather evidence, clarify or abstain? [Related work](docs/topics/reliability.md#uncertainty)

- [RTS](docs/papers.md#p36) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Detects uncertain schema-linking decisions to determine when to abstain or ask the user for confirmation. <sub>[PACMMOD (SIGMOD)&nbsp;2025](https://doi.org/10.1145/3709719)</sub>
- [FINCH 2.0](docs/papers.md#p60) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests when to query, clarify or abstain in financial conversations. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.14463)</sub>
  - [FINCH 2.0](docs/benchmarks.md#b14) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Tests when to query, clarify or decline across financial dialogues and adversarial variants. <sub>[Source](https://arxiv.org/abs/2612.14463)</sub>
- [SQLConsensus](docs/papers.md#p62) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines agreement on results and clause structure to prioritize queries for review. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.05176)</sub>
- [RefGRPO](docs/papers.md#p68) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Rewards agents for recognizing both correct answers and their own mistakes. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.14211)</sub>

<a id="tag-governance"></a>

### Security, Privacy & Data Governance

How can teams control access to data and tools, protect sensitive information and audit agent actions? [Related work](docs/topics/reliability.md#governance)

- [CAREFUL](docs/papers.md#p69) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests database actions against permissions, concurrent changes, business rules and resource limits. <sub>[NeurIPS&nbsp;2026](https://neurips.cc/virtual/2026/poster/139633)</sub>
  - [CAREFUL](docs/benchmarks.md#b15) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="Benchmark" title="Benchmark"> — Checks database actions and final states under concurrent updates and access restrictions. <sub>[GitHub](https://github.com/haonanw98/careful-bench)</sub>
- [Text-to-SQL RBAC](docs/papers.md#p132) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Pairs each database question with different roles to measure SQL correctness, access violations and unnecessary refusals. <sub>[PACMMOD (SIGMOD)&nbsp;2026](https://doi.org/10.1145/3837098)</sub>
- [Warehouse Data Access](docs/reports.md#i25) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Evaluates preview requests against the requester’s purpose and the data owner’s procedures. <sub>[Meta](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/)</sub>

<a id="tag-evaluation"></a>
<a id="tag-efficiency"></a>

### System Evaluation & Runtime Optimization

How can teams design evaluations, monitor deployed systems and measure trade-offs between accuracy, latency and cost?

Technical tags · [System Evaluation & Observability](docs/topics/reliability.md#evaluation) · [Cost & Execution Efficiency](docs/topics/reliability.md#efficiency)

- [ROSE](docs/papers.md#p37) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Judges SQL against user intent, then uses the reference query to challenge the judgment and flag ambiguity or reference errors. <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.257/)</sub>
- [GEX](docs/papers.md#p61) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Introduces grounded execution match (GEX) to identify apparently correct SQL that relies on unretrieved tables or familiar identifier values. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.11688)</sub>
- [SQL Tool Ablation](docs/papers.md#p63) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses a read-only substitute that preserves schema information without translation to separate a tool's operational and informational contributions. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.41327)</sub>
- [Text-to-SQL Annotation Errors](docs/papers.md#p90) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Audits annotations in BIRD and Spider 2.0-Snow and measures how corrections change rankings on a BIRD subset. <sub>[PVLDB&nbsp;2026](https://doi.org/10.14778/3796195.3796206)</sub>
- [DAComp](docs/papers.md#p110) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests warehouse design, SQL pipeline implementation, changes to existing pipelines and open-ended business analysis separately. <sub>[ICLR&nbsp;2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/aad9770292214981177c694368fae6e2-Abstract-Conference.html)</sub>
- [Dr.Spider](docs/papers.md#p128) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Uses 17 paired tests to distinguish resilience to schema and wording changes from sensitivity to changes in query intent. <sub>[ICLR&nbsp;2023](https://openreview.net/forum?id=Wc5bmZZU9cy)</sub>
- [Cortex Analyst Evaluations](docs/reports.md#i09) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Withholds test queries from examples and reruns them after semantic view changes. <sub>[Snowflake](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations)</sub>
- [Agentic Analytics Benchmark](docs/reports.md#i16) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Compares answer quality, turns, latency and cost in a synthetic warehouse. <sub>[ClickHouse](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist)</sub>
- [BigQuery & Looker](docs/reports.md#i18) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Separates operational traces from conversation logs and limits estimated scan volume. <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker)</sub>
- [Data Agent Simulation](docs/reports.md#i19) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="Report" title="Report"> — Simulates conflicting definitions and duplicate rows to check whether tests expose common mistakes. <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents)</sub>
- [Data Agent MNIST](docs/projects.md#o32) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Compares agents on a warehouse snapshot using multiple models to score data and written answers. <sub>[GitHub](https://github.com/ClickHouse/data-agent-mnist)</sub>

[Full topic index](docs/topics/reliability.md) · [↑ Back to contents](#top)

<a id="preparation"></a>

## Data Preparation

- [DocETL](docs/papers.md#p43) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Automatically rewrites document-processing pipelines and evaluates candidate plans on samples using task-specific validation criteria. <sub>[PVLDB&nbsp;2025](https://doi.org/10.14778/3746405.3746426)</sub>
  - [DocETL](docs/projects.md#o13) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Defines document transformations with prompts and output schemas and compares alternatives by quality and cost. <sub>[GitHub](https://github.com/ucbepic/docetl)</sub>
- [AutoPrep](docs/papers.md#p44) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Derives and normalizes columns based on the question a table must answer. <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf)</sub>
- [SpreadsheetBench](docs/papers.md#p99) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Tests spreadsheet programs on multiple workbooks per instruction to check whether they handle changes in cell values. <sub>[NeurIPS Datasets and Benchmarks&nbsp;2024](https://proceedings.neurips.cc/paper_files/paper/2024/hash/ac840df270ac537dd74530a15c332684-Abstract-Datasets_and_Benchmarks_Track.html)</sub>
- [MegaTran](docs/papers.md#p104) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Infers transformation rules from sparse examples, then tests generated code and retrieves documentation when needed. <sub>[PVLDB&nbsp;2025](https://doi.org/10.14778/3742728.3742734)</sub>
- [Data Agent Kit](docs/projects.md#o33) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="Project" title="Project"> — Generates dbt transformations, BigQuery SQL and modeling notebooks with stepwise checks. <sub>[GitHub](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin)</sub>

[Full topic index](docs/topics/preparation.md) · [↑ Back to contents](#top)

<a id="management"></a>

## Data Management

- [D-Bot](docs/papers.md#p57) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Extracts diagnostic knowledge, retrieves relevant tools and uses tree search and agent collaboration to identify root causes and propose remedies. <sub>[PVLDB&nbsp;2024](https://doi.org/10.14778/3675034.3675043)</sub>
- [Andromeda](docs/papers.md#p105) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Combines live database metrics with past troubleshooting questions and manuals to recommend configuration changes. <sub>[SIGMOD&nbsp;2025](https://doi.org/10.1145/3709663)</sub>
- [GPTuner](docs/papers.md#p126) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Extracts configuration hints from database manuals and uses workload measurements to guide coarse-to-fine Bayesian optimization. <sub>[PVLDB&nbsp;2024](https://www.vldb.org/pvldb/vol17/p1939-tang.pdf)</sub>

[Full topic index](docs/topics/management.md) · [↑ Back to contents](#top)

<a id="guides"></a>

## Surveys & Tutorials

- [Text-to-SQL Survey](docs/papers.md#p47) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Compares prompting and fine-tuning approaches to Text-to-SQL. <sub>[ACM Computing Surveys&nbsp;2025](https://doi.org/10.1145/3737873)</sub>
- [Reasoning and Efficiency in Text-to-SQL](docs/papers.md#p48) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Organizes Text-to-SQL by reasoning and efficiency objectives and compares evidence under different training, search and verification budgets. <sub>[Electronics&nbsp;2026](https://www.mdpi.com/2079-9292/15/21/5003)</sub>
- [A Survey of Data Agents](docs/papers.md#p83) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Defines six levels of autonomy by who makes decisions and carries out each data task. <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2510.23587)</sub>
- [Data Agents: Levels, State of the Art, and Open Problems](docs/papers.md#p84) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Maps data management, preparation and analysis systems to L0–L5 autonomy levels, highlighting the shift from predefined workflows to autonomous orchestration. <sub>[SIGMOD&nbsp;2026](https://arxiv.org/abs/2602.04261)</sub>
- [Next-Generation Database Interfaces](docs/papers.md#p133) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="Paper" title="Paper"> — Surveys Text-to-SQL datasets, metrics and methods and compares how in-context learning and fine-tuning adapt to new databases. <sub>[TKDE&nbsp;2025](https://doi.org/10.1109/TKDE.2025.3609486)</sub>

### Other Learning Resources

- [Awesome Data Agent Papers](docs/resources.md#w06) — A research reading list organized by area, with links to papers and implementations. <sub>[GitHub](https://github.com/SJTU-DMTai/Awesome-Data-Agent-Papers)</sub>
- [Analytics Agent Articles](docs/resources.md#w09) — A collection of engineering articles about building analytics agents, organized by team and problem. <sub>[GitHub](https://github.com/GetCassis/analytics-agent-articles)</sub>
- [Awesome Finance Agents](docs/resources.md#w12) — Groups finance agents, data tools and benchmarks by business function. <sub>[GitHub](https://github.com/aowang-ai/awesome-finance-agents)</sub>
- [Awesome AI Agents](docs/resources.md#w13) — Lists open-source and commercial agents by use case with documentation and repository links. <sub>[GitHub](https://github.com/e2b-dev/awesome-ai-agents)</sub>
- [Awesome List of AI Agents](docs/resources.md#w14) — Organizes agent repositories by technical category and GitHub star growth. <sub>[GitHub](https://github.com/slavakurilyak/awesome-ai-agents)</sub>
- [The Data Engineering Handbook](docs/resources.md#w15) — Guides readers through data engineering tools and workflows with a learning roadmap and hands-on projects. <sub>[GitHub](https://github.com/DataExpert-io/data-engineer-handbook)</sub>
- [Awesome Text2SQL](docs/resources.md#w16) — Organizes Text-to-SQL tutorials and papers by model family and training approach. <sub>[GitHub](https://github.com/eosphoros-ai/Awesome-Text2SQL)</sub>
- [Awesome-LLM-based-Text2SQL](docs/resources.md#w17) — Groups Text-to-SQL papers, datasets and projects by in-context learning and fine-tuning methods. <sub>[GitHub](https://github.com/DEEP-PolyU/Awesome-LLM-based-Text2SQL)</sub>
- [Awesome Data Agents](docs/resources.md#w18) — Indexes papers, case studies and SIGMOD tutorial slides by agent autonomy and data task. <sub>[GitHub](https://github.com/HKUSTDial/awesome-data-agents)</sub>

### Academic Search & General Resources

- [CCF Recommended International Conferences and Journals](docs/resources.md#w01) — Lists computing venues by field, with full names, publishers and CCF classifications. <sub>[Source](https://www.ccf.org.cn/Academic_Evaluation/By_category/)</sub>
- [ACL Anthology](docs/resources.md#w02) — Indexes computational linguistics and NLP papers by venue and year. <sub>[Source](https://aclanthology.org/)</sub>
- [Proceedings of the VLDB Endowment (PVLDB)](docs/resources.md#w03) — Provides a volume index of database research papers alongside submission and reproducibility guidelines. <sub>[Source](https://www.vldb.org/pvldb/)</sub>
- [Proceedings of Machine Learning Research (PMLR)](docs/resources.md#w04) — Maps machine learning conferences and years to proceedings volumes. <sub>[Source](https://proceedings.mlr.press/)</sub>
- [dblp: computer science bibliography](docs/resources.md#w05) — Provides bibliographic records searchable by author, title and venue. <sub>[Source](https://dblp.org/)</sub>
- [arXiv](docs/resources.md#w07) — Lists preprints by subject, including databases, artificial intelligence and multiagent systems. <sub>[Source](https://arxiv.org/)</sub>
- [ACM Digital Library](docs/resources.md#w08) — Provides keyword and venue searches for computing publications, abstracts, citations and full-text links. <sub>[Source](https://dl.acm.org/)</sub>
- [NeurIPS 2026 · Downloads](docs/resources.md#w10) — Lists NeurIPS 2026 papers, workshops and other events by title. <sub>[Source](https://neurips.cc/Downloads/2026)</sub>
- [OpenReview](docs/resources.md#w11) — Helps authors find submission pages by venue, year and track. <sub>[Source](https://openreview.net/)</sub>

[↑ Back to contents](#top) · [简体中文](README.zh-CN.md) · [Contribute](https://github.com/Ran2424/awesome-data-agent/issues/new/choose)
