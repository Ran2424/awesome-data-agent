<h1 align="center">Awesome Data Agent</h1>

<p align="center"><a href="README.md">English</a> · <strong>简体中文</strong></p>

<p align="center"><strong>从 Text-to-SQL 到 Data Agent，持续关注数据智能体领域的研究与实践。</strong></p>

如何让 AI 理解数据、获取所需信息，并完成准确、可靠的数据查询与分析，是本项目关注的核心问题。从自然语言转 SQL，到结合业务知识、工具调用与执行反馈完成复杂分析，相关研究正在不断拓展数据智能体的能力与应用范围。

本项目持续收集和整理相关学术论文、技术报告、开源项目、数据集与评测基准，结合原始资料梳理各项工作的核心思想、技术方法与系统实现，呈现学术研究与工业实践的进展。

<a id="top"></a>

### 领域入门

[综述与教程](#guides) · [系统与工业实践](docs/systems.md)

### 数据智能体全景图

```mermaid
flowchart TB
  subgraph data["数据基础"]
    direction LR
    M("数据管理<br/>监控与诊断数据库") ~~~ P("数据准备<br/>清洗与转换数据")
  end
  subgraph agent["查询与分析"]
    direction LR
    A("01 数据理解<br/>选表、确认指标口径")
    B("02 查询生成<br/>构造可执行查询")
    C("03 自主执行<br/>调用工具、分析结果")
    A <--> B <--> C
  end
  D("04 可信性、安全性与评测<br/>检查权限、核验结果")
  data --> agent
  agent -.- D
  style data fill:#f6f8fa,stroke:#b6c4d1,color:#34455b
  style agent fill:#eff6ff,stroke:#81aae3,color:#173d73
  style D fill:#e2f7f0,stroke:#309882,color:#075e52
  classDef source fill:#fff,stroke:#91a4b7,color:#253850
  classDef step fill:#fff,stroke:#5284ce,color:#163f78
  class M,P source
  class A,B,C step
  linkStyle 1,2 stroke:#5284ce,stroke-width:1.5px
```

权限检查、结果核验和运行监测贯穿数据理解、查询生成与执行分析。智能体可以根据结果重新选表或修改查询。

### 核心研究主题

01　**[<img src="assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解与知识对齐](#understanding)**<br>
　　如何找到相关数据源、表和字段，并结合业务知识确认取值与指标口径？

02　**[<img src="assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成与结构化推理](#query-generation)**<br>
　　如何把自然语言需求转化为正确、可执行的 SQL、语义查询或计算逻辑？

03　**[<img src="assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 自主执行与数据分析](#agentic-analytics)**<br>
　　智能体如何规划任务、调用工具、探索数据，并根据中间结果调整分析步骤？

04　**[<img src="assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信性、安全性与评测](#reliability)**<br>
　　如何核验查询与分析结果，保障数据访问和操作安全，并评测智能体的表现？

### 扩展领域

[数据准备](#preparation) · [数据管理](#management)

<a id="library"></a>

### 资料索引

[论文](docs/papers.md) · [报告与文档](docs/reports.md) · [开源项目](docs/projects.md) · [数据集与评测基准](docs/benchmarks.md) · [学习与检索](docs/resources.md)

<a id="understanding"></a>

## <img src="assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解与知识对齐

<a id="tag-data-discovery"></a>

### 数据发现与数据源定位 · 8

哪些数据库、表、文件或 API 包含所需数据？ [主题详情](docs/topics/understanding.md#data-discovery)

- [LinkAlign](docs/papers.md#p16) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过多轮检索、无关信息过滤和表列提取，在大量相似数据库中定位目标库及查询所需字段。 <sub>[EMNLP&nbsp;2025](https://aclanthology.org/2025.emnlp-main.51/) · [代码](docs/projects.md#o15)</sub>
- [Agentic Analytics Benchmark](docs/reports.md#i16) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在合成数仓中比较查询质量、交互轮数、延迟和费用。 <sub>[ClickHouse](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist)</sub>
- [DataHub Analytics Agent](docs/reports.md#i22) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在写 SQL 前检索术语、表负责人和数据新鲜度。 <sub>[DataHub](https://datahub.com/blog/datahub-analytics-agent/)</sub>
- [QueryGPT](docs/reports.md#i24) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 <sub>[Uber](https://www.uber.com/us/en/blog/query-gpt/)</sub>
- [LlamaIndex](docs/projects.md#o09) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按问题检索相关表，再用查询得到的实体检索文档。 <sub>[GitHub](https://github.com/run-llama/llama_index)</sub>
- [LinkAlign](docs/projects.md#o15) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据多轮检索结果改写问题，选出生成 SQL 所需的数据库、表和字段。 <sub>[GitHub](https://github.com/Satissss/LinkAlign)</sub>
- [DataHub Analytics Agent](docs/projects.md#o21) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 把对话中确认的指标修订建议写回数据目录。 <sub>[GitHub](https://github.com/datahub-project/analytics-agent)</sub>
- [MCP Toolbox for Databases](docs/projects.md#o25) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 把数据库连接和参数化查询封装成可复用的工具。 <sub>[GitHub](https://github.com/googleapis/mcp-toolbox)</sub>

<a id="tag-schema-linking"></a>

### 数据库结构匹配 · 28

问题中的概念对应哪些表和字段，表之间应沿哪些键关联？ [主题详情](docs/topics/understanding.md#schema-linking)

- [Schema GNN](docs/papers.md#p04) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用图神经网络编码数据库表、字段和主外键关系，辅助模型在新数据库上生成 SQL。 <sub>[ACL&nbsp;2019](https://aclanthology.org/P19-1448/)</sub>
- [RAT-SQL](docs/papers.md#p05) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合问题用词、字段取值与主外键关系，在新库中选表选列。 <sub>[ACL&nbsp;2020](https://aclanthology.org/2020.acl-main.677/)</sub>
- [RESDSQL](docs/papers.md#p07) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 先筛选表列，再生成查询骨架和完整 SQL。 <sub>[AAAI&nbsp;2023](https://arxiv.org/abs/2302.05965)</sub>
- [LinkAlign](docs/papers.md#p16) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过多轮检索、无关信息过滤和表列提取，在大量相似数据库中定位目标库及查询所需字段。 <sub>[EMNLP&nbsp;2025](https://aclanthology.org/2025.emnlp-main.51/) · [代码](docs/projects.md#o15)</sub>
- [DSR-SQL](docs/papers.md#p18) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 分别用精简和完整的数据库结构生成 SQL，再依据执行反馈修订和合并候选，弥补筛表遗漏。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1688/)</sub>
- [FLINT](docs/papers.md#p20) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过实体键值查找、相似 SQL 模板检索和外键链筛选，解决金融数据库中的不透明 ID 与复杂多表关联问题。 <sub>[EMNLP Industry&nbsp;2026](https://aclanthology.org/2026.emnlp-industry.42/)</sub>
- [ADEPT-SQL](docs/papers.md#p21) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合专业术语扩展、表列匹配和历史查询检索，为企业数据库中的小型开源模型提供 SQL 生成上下文。 <sub>[ACL System Demonstrations&nbsp;2025](https://aclanthology.org/2025.acl-demo.27/)</sub>
- [DRAG](docs/papers.md#p24) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建 BIRD-Ent 和 Spider-Ent 企业级评测，并分别检索海量表结构与分散业务知识以生成 SQL。 <sub>[Findings of EMNLP&nbsp;2026](https://aclanthology.org/2026.findings-emnlp.1971/) · [BIRD-Ent](docs/benchmarks.md#b09) · [Spider-Ent](docs/benchmarks.md#b10)</sub>
- [SGU-SQL](docs/papers.md#p26) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 对齐问题与库表结构，按 SQL 语法拆解复杂查询。 <sub>[ICML&nbsp;2025](https://proceedings.mlr.press/v267/zhang25k.html)</sub>
- [MARS-SQL](docs/papers.md#p31) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将表列匹配、SQL 生成和候选验证分配给三个智能体，并通过多轮强化学习训练生成智能体利用执行反馈。 <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/yang26dh.html) · [代码](docs/projects.md#o16)</sub>
- [RTS](docs/papers.md#p36) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在表列匹配时识别模型不确定的选择，据此决定是否暂停作答或请用户确认。 <sub>[PACMMOD (SIGMOD)&nbsp;2025](https://doi.org/10.1145/3709719)</sub>
- [OpenSQL](docs/papers.md#p39) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将少量问句—SQL 对扩展为表列选择、查询推理和候选比较的中间监督，训练开源查询模型。 <sub>[PVLDB&nbsp;2026](https://doi.org/10.14778/3801059.3801074)</sub>
- [AgentSM](docs/papers.md#p42) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将历史探索、执行和验证轨迹整理为可复用的结构化程序，指导后续查询，减少重复试查。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2601.15709)</sub>
- [Text-to-SQL Survey](docs/papers.md#p47) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从提示设计和模型微调两条路线梳理自然语言查询方法。 <sub>[ACM Computing Surveys&nbsp;2025](https://doi.org/10.1145/3737873)</sub>
- [ReFoRCE](docs/papers.md#p54) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 压缩大型数据库结构，并行生成和修订 SQL，以执行结果投票；对不确定的候选再主动探查字段。 <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2502.00675)</sub>
- [CHESS](docs/papers.md#p55) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将值与字段说明检索、表列筛选、候选 SQL 生成和自然语言测试交给四类智能体协作完成。 <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2405.16755)</sub>
- [MAC-SQL](docs/papers.md#p56) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 分工完成表列筛选、子查询生成和执行纠错。 <sub>[COLING&nbsp;2025](https://aclanthology.org/2025.coling-main.36/)</sub>
- [DevRev NL2SQL](docs/papers.md#p75) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建嵌套企业 Schema 评测，并通过按需元数据检索、连接与聚合粒度检查及错误修复控制单候选 SQL 生成成本。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2609.04641) · [评测](docs/benchmarks.md#b20)</sub>
- [APEX-SQL](docs/papers.md#p76) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用逻辑计划提出数据假设，并行探查真实字段与关联关系，再按探查结果和操作检查规则生成、修订 SQL。 <sub>[KDD&nbsp;2026](https://doi.org/10.1145/3770855.3818075) · [代码](docs/projects.md#o26)</sub>
- [Looker Conversational Analytics](docs/reports.md#i04) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 把业务用语映射到 LookML 维度与度量，遇到歧义时抽样或追问。 <sub>[Google Cloud](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview)</sub>
- [QueryGPT](docs/reports.md#i24) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 <sub>[Uber](https://www.uber.com/us/en/blog/query-gpt/)</sub>
- [XiYan-SQL](docs/projects.md#o03) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从不同路径生成 SQL，用执行反馈修订并选出候选。 <sub>[GitHub](https://github.com/XGenerationLab/XiYan-SQL)</sub>
- [Dataherald](docs/projects.md#o04) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按问题检索表描述和示例查询，在试运行后修订 SQL。 <sub>[GitHub](https://github.com/Dataherald/dataherald)</sub>
- [LinkAlign](docs/projects.md#o15) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据多轮检索结果改写问题，选出生成 SQL 所需的数据库、表和字段。 <sub>[GitHub](https://github.com/Satissss/LinkAlign)</sub>
- [SQLBot](docs/projects.md#o23) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 补全多轮提问中的分析意图，匹配术语、数据表和查询示例。 <sub>[GitHub](https://github.com/dataease/SQLBot)</sub>
- [APEX-SQL](docs/projects.md#o26) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将问题拆成计算步骤，并行探查候选表，用实际取值和报错修订 SQL。 <sub>[GitHub](https://github.com/Tencent/APEX-SQL-Project)</sub>
- [BIRD-Ent](docs/benchmarks.md#b09) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 扩大候选表范围，将业务规则分散到文档中，考查生成 SQL 前的检索能力。 <sub>[原文](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)</sub>
- [Spider-Ent](docs/benchmarks.md#b10) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 通过分层命名、缩写和冗余表列，测试模型能否在相似结构中找对字段。 <sub>[原文](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)</sub>

<a id="tag-value-linking"></a>

### 实体与取值匹配 · 14

用户提到的实体、别名或类别在数据中用什么值或编码表示？ [主题详情](docs/topics/understanding.md#value-linking)

- [RAT-SQL](docs/papers.md#p05) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合问题用词、字段取值与主外键关系，在新库中选表选列。 <sub>[ACL&nbsp;2020](https://aclanthology.org/2020.acl-main.677/)</sub>
- [BIRD](docs/papers.md#p08) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在大型数据库上同时衡量查询结果是否正确、执行是否高效。 <sub>[NeurIPS&nbsp;2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [评测](docs/benchmarks.md#b04)</sub>
- [VLD-Bench](docs/papers.md#p19) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 系统比较值链接方法，并用 VLD-Bench 的 18 类表达差异检验模型能否匹配数据库中的实际取值。 <sub>[PACMMOD (SIGMOD)&nbsp;2026](https://doi.org/10.1145/3802029) · [评测](docs/benchmarks.md#b11)</sub>
- [FLINT](docs/papers.md#p20) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过实体键值查找、相似 SQL 模板检索和外键链筛选，解决金融数据库中的不透明 ID 与复杂多表关联问题。 <sub>[EMNLP Industry&nbsp;2026](https://aclanthology.org/2026.emnlp-industry.42/)</sub>
- [SDE-SQL](docs/papers.md#p28) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 不依赖预设问句—SQL 示例，主动执行 SQL 探针，获取真实取值和字段信息并逐步修订查询。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.116/)</sub>
- [PV-SQL](docs/papers.md#p34) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 先执行 SQL 探针核实字段和取值，再用规则生成的约束清单逐项检查、修订查询。 <sub>[Findings of ACL&nbsp;2026](https://aclanthology.org/2026.findings-acl.1286/)</sub>
- [CHESS](docs/papers.md#p55) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将值与字段说明检索、表列筛选、候选 SQL 生成和自然语言测试交给四类智能体协作完成。 <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2405.16755)</sub>
- [APEX-SQL](docs/papers.md#p76) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用逻辑计划提出数据假设，并行探查真实字段与关联关系，再按探查结果和操作检查规则生成、修订 SQL。 <sub>[KDD&nbsp;2026](https://doi.org/10.1145/3770855.3818075) · [代码](docs/projects.md#o26)</sub>
- [Genie Agent](docs/reports.md#i02) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 用同义词、指标表达式和回归用例减少选列与计算错误。 <sub>[Databricks](https://docs.databricks.com/aws/en/genie-agents/best-practices)</sub>
- [Looker Conversational Analytics](docs/reports.md#i04) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 把业务用语映射到 LookML 维度与度量，遇到歧义时抽样或追问。 <sub>[Google Cloud](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview)</sub>
- [XiYan-SQL](docs/projects.md#o03) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从不同路径生成 SQL，用执行反馈修订并选出候选。 <sub>[GitHub](https://github.com/XGenerationLab/XiYan-SQL)</sub>
- [LlamaIndex](docs/projects.md#o09) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按问题检索相关表，再用查询得到的实体检索文档。 <sub>[GitHub](https://github.com/run-llama/llama_index)</sub>
- [BIRD](docs/benchmarks.md#b04) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 测试模型能否处理格式不一的字段值，并比较有无外部知识提示时的查询结果。 <sub>[原文](https://bird-bench.github.io/)</sub>
- [VLD-Bench](docs/benchmarks.md#b11) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用拼写错误和改述等差异测试问句与数据库取值的匹配。 <sub>[GitHub](https://github.com/athenarc/experimental-analysis-of-value-linking)</sub>

<a id="tag-context-engineering"></a>

### 上下文工程与知识检索 · 32

如何筛选和组织元数据、业务文档与历史查询，给模型提供必要的上下文？ [主题详情](docs/topics/understanding.md#context-engineering)

- [BIRD](docs/papers.md#p08) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在大型数据库上同时衡量查询结果是否正确、执行是否高效。 <sub>[NeurIPS&nbsp;2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [评测](docs/benchmarks.md#b04)</sub>
- [DAIL-SQL](docs/papers.md#p10) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按问题相似度和 SQL 结构挑选示例，控制提示长度。 <sub>[PVLDB&nbsp;2024](https://doi.org/10.14778/3641204.3641221)</sub>
- [Spider 2.0](docs/papers.md#p13) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在企业项目环境中查阅文档、处理 SQL 方言并运行多步查询。 <sub>[ICLR&nbsp;2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · [评测](docs/benchmarks.md#b06)</sub>
- [DCG-SQL](docs/papers.md#p17) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按问题与表列之间的关系检索结构相似的查询示例。 <sub>[ACL&nbsp;2025](https://aclanthology.org/2025.acl-long.748/)</sub>
- [FLINT](docs/papers.md#p20) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过实体键值查找、相似 SQL 模板检索和外键链筛选，解决金融数据库中的不透明 ID 与复杂多表关联问题。 <sub>[EMNLP Industry&nbsp;2026](https://aclanthology.org/2026.emnlp-industry.42/)</sub>
- [ADEPT-SQL](docs/papers.md#p21) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合专业术语扩展、表列匹配和历史查询检索，为企业数据库中的小型开源模型提供 SQL 生成上下文。 <sub>[ACL System Demonstrations&nbsp;2025](https://aclanthology.org/2025.acl-demo.27/)</sub>
- [LinkedIn Text-to-SQL](docs/papers.md#p22) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将企业元数据、历史 SQL、文档和代码构建为知识图谱，供查询智能体检索上下文、生成和修复 SQL。 <sub>[AAE Workshop @ KDD&nbsp;2025](https://arxiv.org/abs/2507.14372)</sub>
- [EntSQL](docs/papers.md#p23) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用包含企业私有业务知识的长文档评测模型能否理解指标口径和报表规则，并据此生成正确 SQL。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.03363) · [评测](docs/benchmarks.md#b12)</sub>
- [DRAG](docs/papers.md#p24) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建 BIRD-Ent 和 Spider-Ent 企业级评测，并分别检索海量表结构与分散业务知识以生成 SQL。 <sub>[Findings of EMNLP&nbsp;2026](https://aclanthology.org/2026.findings-emnlp.1971/) · [BIRD-Ent](docs/benchmarks.md#b09) · [Spider-Ent](docs/benchmarks.md#b10)</sub>
- [PASCAL](docs/papers.md#p33) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按信息缺口和交互成本决定查库、翻文档或追问用户。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.465/)</sub>
- [CHESS](docs/papers.md#p55) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将值与字段说明检索、表列筛选、候选 SQL 生成和自然语言测试交给四类智能体协作完成。 <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2405.16755)</sub>
- [GEX](docs/papers.md#p61) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 提出 GEX 指标，通过检查检索证据及重映射后的执行结果，识别依赖隐藏库表或旧标识符的正确查询。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.11688)</sub>
- [Cortex Analyst Verified Queries](docs/reports.md#i01) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 把审核过的问题和 SQL 存入语义模型，追踪后续查询参考了哪个示例。 <sub>[Snowflake](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository)</sub>
- [Genie Agent](docs/reports.md#i02) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 用同义词、指标表达式和回归用例减少选列与计算错误。 <sub>[Databricks](https://docs.databricks.com/aws/en/genie-agents/best-practices)</sub>
- [BigQuery Conversational Analytics](docs/reports.md#i03) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 通过预连接视图、术语表和已验证查询统一业务口径。 <sub>[Google Cloud](https://docs.cloud.google.com/bigquery/docs/conversational-analytics)</sub>
- [Fabric Data Agent](docs/reports.md#i05) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 限定可查询的数据源，配置 SQL 示例和预设 DAX 查询。 <sub>[Microsoft](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)</sub>
- [Select AI](docs/reports.md#i08) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 通过外键元数据和业务视图减少多表查询中的错误连接。 <sub>[Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html)</sub>
- [OpenAI Data Agent](docs/reports.md#i11) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 追溯建表代码，区分字段相似、统计范围不同的数据表。 <sub>[OpenAI](https://openai.com/index/inside-our-in-house-data-agent/)</sub>
- [Claude Tag](docs/reports.md#i12) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在 Slack 中复用团队分析方法，结合故障记录解释指标波动。 <sub>[Anthropic](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)</sub>
- [Vera](docs/reports.md#i15) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 由业务负责人审核测试题，检查智能体能否选对表和指标定义。 <sub>[DoorDash&nbsp;2026-09-16](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)</sub>
- [DataHub Analytics Agent](docs/reports.md#i22) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在写 SQL 前检索术语、表负责人和数据新鲜度。 <sub>[DataHub](https://datahub.com/blog/datahub-analytics-agent/)</sub>
- [Open Source Analytics Agents](docs/reports.md#i23) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 从一个高频问题起步，用参考 SQL 验证业务规则的改动。 <sub>[nao](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/)</sub>
- [QueryGPT](docs/reports.md#i24) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 <sub>[Uber](https://www.uber.com/us/en/blog/query-gpt/)</sub>
- [WrenAI](docs/projects.md#o02) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用 MDL 定义指标与表关系，将逻辑查询转换成目标数据库方言。 <sub>[GitHub](https://github.com/Canner/WrenAI)</sub>
- [Dataherald](docs/projects.md#o04) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按问题检索表描述和示例查询，在试运行后修订 SQL。 <sub>[GitHub](https://github.com/Dataherald/dataherald)</sub>
- [Vanna（原仓库已归档）](docs/projects.md#o05) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据用户组控制工具访问，支持查询结果导出和绘图。 <sub>[GitHub](https://github.com/vanna-ai/vanna)</sub>
- [Datus Agent](docs/projects.md#o19) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从指标库匹配业务问题，缺少适用指标时说明原因。 <sub>[GitHub](https://github.com/Datus-ai/Datus-agent)</sub>
- [nao](docs/projects.md#o20) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 联查数仓与本地文件，生成可分享的交互式报表。 <sub>[GitHub](https://github.com/getnao/nao)</sub>
- [DataHub Analytics Agent](docs/projects.md#o21) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 把对话中确认的指标修订建议写回数据目录。 <sub>[GitHub](https://github.com/datahub-project/analytics-agent)</sub>
- [SQLBot](docs/projects.md#o23) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 补全多轮提问中的分析意图，匹配术语、数据表和查询示例。 <sub>[GitHub](https://github.com/dataease/SQLBot)</sub>
- [BIRD-Ent](docs/benchmarks.md#b09) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 扩大候选表范围，将业务规则分散到文档中，考查生成 SQL 前的检索能力。 <sub>[原文](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)</sub>
- [EntSQL](docs/benchmarks.md#b12) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 要求模型从企业文档中提取业务规则，针对中英文问题执行查询并提交结果表。 <sub>[原文](https://huggingface.co/datasets/XuWave/Rethinking_Enterprise_Text_to_SQL)</sub>

<a id="tag-semantic-layer"></a>

### 业务语义与语义层 · 19

如何统一定义指标、维度、关联关系与计算口径？ [主题详情](docs/topics/understanding.md#semantic-layer)

- [QUVI](docs/papers.md#p53) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 让智能体生成语义模型查询（SMQ），由确定性引擎编译为目标方言 SQL，再由智能体组合、检查和执行。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.31041)</sub>
- [ByteDance Data Agent](docs/papers.md#p59) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以证据、计划、结果三类契约约束大数据诊断与分析，并用 Pacta 领域语言和确定性编译器生成受业务语义约束的 SQL。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.10222)</sub>
- [SQL Tool Ablation](docs/papers.md#p63) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用只读替代工具保留字段信息但移除 SQL 翻译功能，分离工具的执行贡献和信息获取贡献。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.41327)</sub>
- [QwenPaw-Data](docs/papers.md#p74) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用 DataBridge 组织数据证据、Skill-Hub 沉淀专家方法、Host 执行分析并保存产物，将反馈持续转化为可复用知识。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.11019)</sub>
- [Cortex Analyst Verified Queries](docs/reports.md#i01) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 把审核过的问题和 SQL 存入语义模型，追踪后续查询参考了哪个示例。 <sub>[Snowflake](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository)</sub>
- [Genie Agent](docs/reports.md#i02) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 用同义词、指标表达式和回归用例减少选列与计算错误。 <sub>[Databricks](https://docs.databricks.com/aws/en/genie-agents/best-practices)</sub>
- [BigQuery Conversational Analytics](docs/reports.md#i03) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 通过预连接视图、术语表和已验证查询统一业务口径。 <sub>[Google Cloud](https://docs.cloud.google.com/bigquery/docs/conversational-analytics)</sub>
- [Looker Conversational Analytics](docs/reports.md#i04) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 把业务用语映射到 LookML 维度与度量，遇到歧义时抽样或追问。 <sub>[Google Cloud](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview)</sub>
- [Select AI](docs/reports.md#i08) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 通过外键元数据和业务视图减少多表查询中的错误连接。 <sub>[Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html)</sub>
- [Vera](docs/reports.md#i15) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 由业务负责人审核测试题，检查智能体能否选对表和指标定义。 <sub>[DoorDash&nbsp;2026-09-16](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)</sub>
- [Google Data Cloud](docs/reports.md#i20) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 用目录关联指标公式、底表和连接路径，在不同环境部署智能体。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud)</sub>
- [ChatGPT Work](docs/reports.md#i21) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 从指标追问生成团队可编辑、可刷新的分析看板。 <sub>[OpenAI](https://openai.com/index/put-data-to-work/)</sub>
- [DB-GPT](docs/projects.md#o01) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将版本化的指标定义与可复用的分析流程结合，保留查询和结果表。 <sub>[GitHub](https://github.com/eosphoros-ai/DB-GPT)</sub>
- [WrenAI](docs/projects.md#o02) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用 MDL 定义指标与表关系，将逻辑查询转换成目标数据库方言。 <sub>[GitHub](https://github.com/Canner/WrenAI)</sub>
- [MetricFlow](docs/projects.md#o11) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据指标、维度和时间范围规划连接与聚合，生成 SQL。 <sub>[GitHub](https://github.com/dbt-labs/metricflow)</sub>
- [Cube](docs/projects.md#o12) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 让 BI 工具与智能体共享指标、关联关系和权限规则。 <sub>[GitHub](https://github.com/cube-js/cube)</sub>
- [Datus Agent](docs/projects.md#o19) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从指标库匹配业务问题，缺少适用指标时说明原因。 <sub>[GitHub](https://github.com/Datus-ai/Datus-agent)</sub>
- [Lightdash](docs/projects.md#o24) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 让仪表盘和分析智能体共用 dbt 或 YAML 中的指标定义。 <sub>[GitHub](https://github.com/lightdash/lightdash)</sub>
- [Semantic Model Generator](docs/projects.md#o35) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从 Snowflake 表和视图生成语义模型草稿，现已由 Snowsight 原生工具接替。 <sub>[GitHub](https://github.com/Snowflake-Labs/semantic-model-generator)</sub>

<a id="tag-ontology"></a>

### 知识图谱与本体 · 6

如何表达业务实体及其关系，并映射到底层数据？ [主题详情](docs/topics/understanding.md#ontology)

- [LinkedIn Text-to-SQL](docs/papers.md#p22) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将企业元数据、历史 SQL、文档和代码构建为知识图谱，供查询智能体检索上下文、生成和修复 SQL。 <sub>[AAE Workshop @ KDD&nbsp;2025](https://arxiv.org/abs/2507.14372)</sub>
- [DataLab](docs/papers.md#p51) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以可编辑计算笔记本统一数据准备、查询和制图，通过企业知识与智能体间的信息共享贯通 BI 工作流。 <sub>[ICDE&nbsp;2025](https://doi.org/10.1109/ICDE65448.2025.00326)</sub>
- [QwenPaw-Data](docs/papers.md#p74) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用 DataBridge 组织数据证据、Skill-Hub 沉淀专家方法、Host 执行分析并保存产物，将反馈持续转化为可复用知识。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.11019)</sub>
- [Fabric Data Agent](docs/reports.md#i05) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 限定可查询的数据源，配置 SQL 示例和预设 DAX 查询。 <sub>[Microsoft](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)</sub>
- [Fabric Ontology](docs/reports.md#i06) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 从业务实体定位底层表，在运行记录中排查映射错误。 <sub>[Microsoft](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources)</sub>
- [AIP Analyst](docs/reports.md#i07) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 沿本体关系查找对象，对对象集进行分组和汇总。 <sub>[Palantir](https://www.palantir.com/docs/foundry/aip-analyst/capabilities)</sub>

[查看全部相关资料](docs/topics/understanding.md) · [↑ 返回目录](#top)

<a id="query-generation"></a>

## <img src="assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成与结构化推理

<a id="tag-text-to-sql"></a>

### SQL 生成与约束解码 · 54

如何从问题生成 SQL，并在生成过程中约束语法和字段引用？ [主题详情](docs/topics/query-generation.md#text-to-sql)

- [Seq2SQL](docs/papers.md#p01) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 分别预测聚合操作、目标列和筛选条件，用 SQL 执行反馈训练条件生成。 <sub>[arXiv&nbsp;2017](https://arxiv.org/abs/1709.00103) · [WikiSQL](docs/benchmarks.md#b01)</sub>
- [Spider](docs/papers.md#p02) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用训练时未见过的数据库检验多表连接和嵌套查询。 <sub>[EMNLP&nbsp;2018](https://aclanthology.org/D18-1425/) · [评测](docs/benchmarks.md#b02)</sub>
- [CoSQL](docs/papers.md#p03) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 收录用户与 SQL 专家澄清需求的多轮对话，评测意图识别、SQL 生成和结果解释。 <sub>[EMNLP-IJCNLP&nbsp;2019](https://aclanthology.org/D19-1204/) · [评测](docs/benchmarks.md#b03)</sub>
- [Schema GNN](docs/papers.md#p04) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用图神经网络编码数据库表、字段和主外键关系，辅助模型在新数据库上生成 SQL。 <sub>[ACL&nbsp;2019](https://aclanthology.org/P19-1448/)</sub>
- [RAT-SQL](docs/papers.md#p05) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合问题用词、字段取值与主外键关系，在新库中选表选列。 <sub>[ACL&nbsp;2020](https://aclanthology.org/2020.acl-main.677/)</sub>
- [PICARD](docs/papers.md#p06) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 逐步解析生成中的 SQL，提前排除语法错误和无效字段。 <sub>[EMNLP&nbsp;2021](https://aclanthology.org/2021.emnlp-main.779/)</sub>
- [RESDSQL](docs/papers.md#p07) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 先筛选表列，再生成查询骨架和完整 SQL。 <sub>[AAAI&nbsp;2023](https://arxiv.org/abs/2302.05965)</sub>
- [BIRD](docs/papers.md#p08) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在大型数据库上同时衡量查询结果是否正确、执行是否高效。 <sub>[NeurIPS&nbsp;2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [评测](docs/benchmarks.md#b04)</sub>
- [StructGPT](docs/papers.md#p09) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按需读取图谱、表格和数据库，逐步收集回答问题所需的证据。 <sub>[EMNLP&nbsp;2023](https://aclanthology.org/2023.emnlp-main.574/)</sub>
- [DAIL-SQL](docs/papers.md#p10) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按问题相似度和 SQL 结构挑选示例，控制提示长度。 <sub>[PVLDB&nbsp;2024](https://doi.org/10.14778/3641204.3641221)</sub>
- [ADEPT-SQL](docs/papers.md#p21) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合专业术语扩展、表列匹配和历史查询检索，为企业数据库中的小型开源模型提供 SQL 生成上下文。 <sub>[ACL System Demonstrations&nbsp;2025](https://aclanthology.org/2025.acl-demo.27/)</sub>
- [LinkedIn Text-to-SQL](docs/papers.md#p22) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将企业元数据、历史 SQL、文档和代码构建为知识图谱，供查询智能体检索上下文、生成和修复 SQL。 <sub>[AAE Workshop @ KDD&nbsp;2025](https://arxiv.org/abs/2507.14372)</sub>
- [EntSQL](docs/papers.md#p23) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用包含企业私有业务知识的长文档评测模型能否理解指标口径和报表规则，并据此生成正确 SQL。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.03363) · [评测](docs/benchmarks.md#b12)</sub>
- [GBV-SQL](docs/papers.md#p35) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把生成的 SQL 译回自然语言，检查是否偏离原意。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.837/)</sub>
- [Text-to-SQL Survey](docs/papers.md#p47) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从提示设计和模型微调两条路线梳理自然语言查询方法。 <sub>[ACM Computing Surveys&nbsp;2025](https://doi.org/10.1145/3737873)</sub>
- [Reasoning and Efficiency in Text-to-SQL](docs/papers.md#p48) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按推理能力与资源效率两类研究目标梳理 Text-to-SQL，并比较不同训练、搜索和验证条件下的结果。 <sub>[Electronics&nbsp;2026](https://www.mdpi.com/2079-9292/15/21/5003)</sub>
- [CHESS](docs/papers.md#p55) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将值与字段说明检索、表列筛选、候选 SQL 生成和自然语言测试交给四类智能体协作完成。 <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2405.16755)</sub>
- [MAC-SQL](docs/papers.md#p56) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 分工完成表列筛选、子查询生成和执行纠错。 <sub>[COLING&nbsp;2025](https://aclanthology.org/2025.coling-main.36/)</sub>
- [Rethinking Decomposition](docs/papers.md#p64) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在控制输入和验证流程的试点实验中，比较直接生成与任务分解，未观察到分解带来的显著准确率提升。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.38183)</sub>
- [TSSDA](docs/papers.md#p81) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 根据时序 SQL 的语法和语义约束自主生成多样化问句—SQL 数据，构建 TERN 评测基准。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.02132) · [TERN](docs/benchmarks.md#b17)</sub>
- [Genie Agent](docs/reports.md#i02) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 用同义词、指标表达式和回归用例减少选列与计算错误。 <sub>[Databricks](https://docs.databricks.com/aws/en/genie-agents/best-practices)</sub>
- [Fabric Data Agent](docs/reports.md#i05) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 限定可查询的数据源，配置 SQL 示例和预设 DAX 查询。 <sub>[Microsoft](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)</sub>
- [Select AI](docs/reports.md#i08) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 通过外键元数据和业务视图减少多表查询中的错误连接。 <sub>[Oracle](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html)</sub>
- [DataHub Analytics Agent](docs/reports.md#i22) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在写 SQL 前检索术语、表负责人和数据新鲜度。 <sub>[DataHub](https://datahub.com/blog/datahub-analytics-agent/)</sub>
- [QueryGPT](docs/reports.md#i24) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 <sub>[Uber](https://www.uber.com/us/en/blog/query-gpt/)</sub>
- [DB-GPT](docs/projects.md#o01) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将版本化的指标定义与可复用的分析流程结合，保留查询和结果表。 <sub>[GitHub](https://github.com/eosphoros-ai/DB-GPT)</sub>
- [WrenAI](docs/projects.md#o02) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用 MDL 定义指标与表关系，将逻辑查询转换成目标数据库方言。 <sub>[GitHub](https://github.com/Canner/WrenAI)</sub>
- [XiYan-SQL](docs/projects.md#o03) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从不同路径生成 SQL，用执行反馈修订并选出候选。 <sub>[GitHub](https://github.com/XGenerationLab/XiYan-SQL)</sub>
- [Dataherald](docs/projects.md#o04) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按问题检索表描述和示例查询，在试运行后修订 SQL。 <sub>[GitHub](https://github.com/Dataherald/dataherald)</sub>
- [Vanna（原仓库已归档）](docs/projects.md#o05) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据用户组控制工具访问，支持查询结果导出和绘图。 <sub>[GitHub](https://github.com/vanna-ai/vanna)</sub>
- [SQLCoder](docs/projects.md#o06) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将自然语言问题与库表结构转换成 SQL。 <sub>[GitHub](https://github.com/defog-ai/sqlcoder)</sub>
- [PandasAI](docs/projects.md#o07) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用自然语言查询数据框，借助 DuckDB 和 Python 生成图表。 <sub>[GitHub](https://github.com/Sinaptik-AI/pandas-ai)</sub>
- [LlamaIndex](docs/projects.md#o09) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按问题检索相关表，再用查询得到的实体检索文档。 <sub>[GitHub](https://github.com/run-llama/llama_index)</sub>
- [MARS-SQL](docs/projects.md#o16) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 训练模型执行试探查询，根据数据库返回的结果调整后续 SQL。 <sub>[GitHub](https://github.com/YangHaolin0526/MARS-SQL)</sub>
- [Datus Agent](docs/projects.md#o19) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从指标库匹配业务问题，缺少适用指标时说明原因。 <sub>[GitHub](https://github.com/Datus-ai/Datus-agent)</sub>
- [DataHub Analytics Agent](docs/projects.md#o21) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 把对话中确认的指标修订建议写回数据目录。 <sub>[GitHub](https://github.com/datahub-project/analytics-agent)</sub>
- [SQLBot](docs/projects.md#o23) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 补全多轮提问中的分析意图，匹配术语、数据表和查询示例。 <sub>[GitHub](https://github.com/dataease/SQLBot)</sub>
- [APEX-SQL](docs/projects.md#o26) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将问题拆成计算步骤，并行探查候选表，用实际取值和报错修订 SQL。 <sub>[GitHub](https://github.com/Tencent/APEX-SQL-Project)</sub>
- [SquRL](docs/projects.md#o27) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 训练小模型按问题选择解析、生成和优化组件。 <sub>[GitHub](https://github.com/Satissss/SquRL)</sub>
- [MERIT](docs/projects.md#o29) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 分别检索历史解题策略和单步工具调用记录，指导多轮 SQL 生成。 <sub>[GitHub](https://github.com/YiboWANG214/MERIT)</sub>
- [Data Agent Kit](docs/projects.md#o33) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 生成 dbt 转换、BigQuery 查询和可逐步检查的建模笔记本。 <sub>[GitHub](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin)</sub>
- [WikiSQL](docs/benchmarks.md#b01) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 通过单表查询分别检验 SQL 结构和执行结果是否与参考答案一致。 <sub>[GitHub](https://github.com/salesforce/WikiSQL)</sub>
- [Spider](docs/benchmarks.md#b02) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在未见过的数据库上测试多表连接和嵌套查询生成。 <sub>[GitHub](https://github.com/taoyds/spider)</sub>
- [CoSQL](docs/benchmarks.md#b03) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 分别按单轮问题和整段对话评测多轮 SQL 生成。 <sub>[原文](https://yale-lily.github.io/cosql)</sub>
- [BIRD](docs/benchmarks.md#b04) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 测试模型能否处理格式不一的字段值，并比较有无外部知识提示时的查询结果。 <sub>[原文](https://bird-bench.github.io/)</sub>
- [VLD-Bench](docs/benchmarks.md#b11) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用拼写错误和改述等差异测试问句与数据库取值的匹配。 <sub>[GitHub](https://github.com/athenarc/experimental-analysis-of-value-linking)</sub>
- [EntSQL](docs/benchmarks.md#b12) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 要求模型从企业文档中提取业务规则，针对中英文问题执行查询并提交结果表。 <sub>[原文](https://huggingface.co/datasets/XuWave/Rethinking_Enterprise_Text_to_SQL)</sub>
- [FINCH 2.0](docs/benchmarks.md#b14) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用金融对话及其对抗变体测试模型何时应查询、追问或拒答。 <sub>[原文](https://arxiv.org/abs/2612.14463)</sub>
- [CAREFUL](docs/benchmarks.md#b15) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在并发更新和权限约束下核对智能体的操作及数据库最终状态。 <sub>[GitHub](https://github.com/haonanw98/careful-bench)</sub>
- [ABISS](docs/benchmarks.md#b16) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 允许智能体追问澄清，分别检验可回答问题的 SQL 结果和无法回答时的解释。 <sub>[GitHub](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction)</sub>
- [TERN](docs/benchmarks.md#b17) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在工业时序数据库上检验生成的查询能否执行并返回参考结果。 <sub>[GitHub](https://github.com/chris265100/TSSDA)</sub>
- [DevRev NL2SQL](docs/benchmarks.md#b20) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用涉及数组展开与多跳关联的问题测试嵌套 SQL 生成。 <sub>[原文](https://arxiv.org/abs/2609.04641)</sub>
- [Awesome Text2SQL](docs/resources.md#w16) — 按模型路线查找自然语言转 SQL 的教程和论文。 <sub>[GitHub](https://github.com/eosphoros-ai/Awesome-Text2SQL)</sub>
- [Awesome-LLM-based-Text2SQL](docs/resources.md#w17) — 按上下文学习与微调方法检索论文、数据集和项目。 <sub>[GitHub](https://github.com/DEEP-PolyU/Awesome-LLM-based-Text2SQL)</sub>

<a id="tag-table-reasoning"></a>

### 表格理解与推理 · 4

如何读懂表格结构，结合多行多列的信息计算答案？ [主题详情](docs/topics/query-generation.md#table-reasoning)

- [StructGPT](docs/papers.md#p09) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按需读取图谱、表格和数据库，逐步收集回答问题所需的证据。 <sub>[EMNLP&nbsp;2023](https://aclanthology.org/2023.emnlp-main.574/)</sub>
- [TAG](docs/papers.md#p12) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把数据库计算和文本理解结合起来，例如先按票房选片，再汇总影评。 <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2408.14717)</sub>
- [AutoPrep](docs/papers.md#p44) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 根据目标问题派生字段、统一格式，生成可直接分析的表。 <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf)</sub>
- [ReAcTable](docs/papers.md#p46) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 根据中间表选择执行 SQL 或 Python，逐步变换数据并回答表格问题。 <sub>[PVLDB&nbsp;2024](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf)</sub>

<a id="tag-complex-sql"></a>

### 复杂查询分解与构造 · 15

如何把多表连接、嵌套查询和聚合拆成子问题，再组合成完整查询？ [主题详情](docs/topics/query-generation.md#complex-sql)

- [Spider](docs/papers.md#p02) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用训练时未见过的数据库检验多表连接和嵌套查询。 <sub>[EMNLP&nbsp;2018](https://aclanthology.org/D18-1425/) · [评测](docs/benchmarks.md#b02)</sub>
- [Spider 2.0](docs/papers.md#p13) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在企业项目环境中查阅文档、处理 SQL 方言并运行多步查询。 <sub>[ICLR&nbsp;2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · [评测](docs/benchmarks.md#b06)</sub>
- [FLINT](docs/papers.md#p20) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过实体键值查找、相似 SQL 模板检索和外键链筛选，解决金融数据库中的不透明 ID 与复杂多表关联问题。 <sub>[EMNLP Industry&nbsp;2026](https://aclanthology.org/2026.emnlp-industry.42/)</sub>
- [DRAG](docs/papers.md#p24) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建 BIRD-Ent 和 Spider-Ent 企业级评测，并分别检索海量表结构与分散业务知识以生成 SQL。 <sub>[Findings of EMNLP&nbsp;2026](https://aclanthology.org/2026.findings-emnlp.1971/) · [BIRD-Ent](docs/benchmarks.md#b09) · [Spider-Ent](docs/benchmarks.md#b10)</sub>
- [SGU-SQL](docs/papers.md#p26) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 对齐问题与库表结构，按 SQL 语法拆解复杂查询。 <sub>[ICML&nbsp;2025](https://proceedings.mlr.press/v267/zhang25k.html)</sub>
- [QUVI](docs/papers.md#p53) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 让智能体生成语义模型查询（SMQ），由确定性引擎编译为目标方言 SQL，再由智能体组合、检查和执行。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.31041)</sub>
- [MAC-SQL](docs/papers.md#p56) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 分工完成表列筛选、子查询生成和执行纠错。 <sub>[COLING&nbsp;2025](https://aclanthology.org/2025.coling-main.36/)</sub>
- [DevRev NL2SQL](docs/papers.md#p75) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建嵌套企业 Schema 评测，并通过按需元数据检索、连接与聚合粒度检查及错误修复控制单候选 SQL 生成成本。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2609.04641) · [评测](docs/benchmarks.md#b20)</sub>
- [PExA](docs/papers.md#p77) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把复杂查询拆成可并行验证的小问题，再合成完整 SQL。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-short.48/)</sub>
- [Spider](docs/benchmarks.md#b02) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在未见过的数据库上测试多表连接和嵌套查询生成。 <sub>[GitHub](https://github.com/taoyds/spider)</sub>
- [Spider 2.0](docs/benchmarks.md#b06) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用企业数据库、项目代码和文档考查字段定位、方言适配和查询执行。 <sub>[原文](https://spider2-sql.github.io/)</sub>
- [BIRD-Ent](docs/benchmarks.md#b09) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 扩大候选表范围，将业务规则分散到文档中，考查生成 SQL 前的检索能力。 <sub>[原文](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)</sub>
- [Spider-Ent](docs/benchmarks.md#b10) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 通过分层命名、缩写和冗余表列，测试模型能否在相似结构中找对字段。 <sub>[原文](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)</sub>
- [TERN](docs/benchmarks.md#b17) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在工业时序数据库上检验生成的查询能否执行并返回参考结果。 <sub>[GitHub](https://github.com/chris265100/TSSDA)</sub>
- [DevRev NL2SQL](docs/benchmarks.md#b20) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用涉及数组展开与多跳关联的问题测试嵌套 SQL 生成。 <sub>[原文](https://arxiv.org/abs/2609.04641)</sub>

<a id="tag-query-compilation"></a>

### 查询表示、改写与编译 · 15

如何把中间表示、语义算子或一种 SQL 方言转换为目标引擎可执行的查询？ [主题详情](docs/topics/query-generation.md#query-compilation)

- [TAG](docs/papers.md#p12) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把数据库计算和文本理解结合起来，例如先按票房选片，再汇总影评。 <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2408.14717)</sub>
- [QBridge](docs/papers.md#p27) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过 Gold Query 将用户问题改写为与 SQL 对齐的中间表示，再用执行和语义反馈核验、修订查询。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.402/)</sub>
- [DocETL](docs/papers.md#p43) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 自动重写复杂文档处理流程，并用样本文档和任务专用检查标准选择更准确的拆分、分块及汇总方案。 <sub>[PVLDB&nbsp;2025](https://doi.org/10.14778/3746405.3746426) · [代码](docs/projects.md#o13)</sub>
- [LOTUS](docs/papers.md#p45) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将自然语言条件引入筛选、连接和聚合等语义算子，在单算子统计准确性约束下优化执行成本。 <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf)</sub>
- [QUVI](docs/papers.md#p53) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 让智能体生成语义模型查询（SMQ），由确定性引擎编译为目标方言 SQL，再由智能体组合、检查和执行。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.31041)</sub>
- [ByteDance Data Agent](docs/papers.md#p59) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以证据、计划、结果三类契约约束大数据诊断与分析，并用 Pacta 领域语言和确定性编译器生成受业务语义约束的 SQL。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.10222)</sub>
- [PARROT](docs/papers.md#p72) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 检查 SQL 跨方言迁移后能否执行并保持结果一致。 <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2509.23338) · [评测](docs/benchmarks.md#b23)</sub>
- [Looker Conversational Analytics](docs/reports.md#i04) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 把业务用语映射到 LookML 维度与度量，遇到歧义时抽样或追问。 <sub>[Google Cloud](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview)</sub>
- [WrenAI](docs/projects.md#o02) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用 MDL 定义指标与表关系，将逻辑查询转换成目标数据库方言。 <sub>[GitHub](https://github.com/Canner/WrenAI)</sub>
- [MindsHub](docs/projects.md#o08) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将计算下推到各数据源，在本地合并跨库结果。 <sub>[GitHub](https://github.com/mindsdb/mindshub)</sub>
- [MetricFlow](docs/projects.md#o11) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据指标、维度和时间范围规划连接与聚合，生成 SQL。 <sub>[GitHub](https://github.com/dbt-labs/metricflow)</sub>
- [Cube](docs/projects.md#o12) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 让 BI 工具与智能体共享指标、关联关系和权限规则。 <sub>[GitHub](https://github.com/cube-js/cube)</sub>
- [Datus Agent](docs/projects.md#o19) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从指标库匹配业务问题，缺少适用指标时说明原因。 <sub>[GitHub](https://github.com/Datus-ai/Datus-agent)</sub>
- [Lightdash](docs/projects.md#o24) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 让仪表盘和分析智能体共用 dbt 或 YAML 中的指标定义。 <sub>[GitHub](https://github.com/lightdash/lightdash)</sub>
- [PARROT](docs/benchmarks.md#b23) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 分别检验跨方言翻译后的 SQL 能否执行，以及结果是否与源库一致。 <sub>[GitHub](https://github.com/OpenDataBox/PARROT)</sub>

<a id="tag-model-training"></a>

### 模型训练与数据构建 · 25

如何构建训练样本并利用示范、偏好或执行反馈训练查询模型？ [主题详情](docs/topics/query-generation.md#model-training)

- [Seq2SQL](docs/papers.md#p01) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 分别预测聚合操作、目标列和筛选条件，用 SQL 执行反馈训练条件生成。 <sub>[arXiv&nbsp;2017](https://arxiv.org/abs/1709.00103) · [WikiSQL](docs/benchmarks.md#b01)</sub>
- [DAIL-SQL](docs/papers.md#p10) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按问题相似度和 SQL 结构挑选示例，控制提示长度。 <sub>[PVLDB&nbsp;2024](https://doi.org/10.14778/3641204.3641221)</sub>
- [SQL-TRAIL](docs/papers.md#p29) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过多轮强化学习训练模型主动查库、依据执行反馈纠错，并按问题难度调整探索轮数。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1677/)</sub>
- [MTSQL-R1](docs/papers.md#p30) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 训练智能体反复生成、执行和修订 SQL，同时借助持久对话记忆核验跨轮意图与条件的一致性。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1563/)</sub>
- [MARS-SQL](docs/papers.md#p31) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将表列匹配、SQL 生成和候选验证分配给三个智能体，并通过多轮强化学习训练生成智能体利用执行反馈。 <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/yang26dh.html) · [代码](docs/projects.md#o16)</sub>
- [SquRL](docs/papers.md#p32) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过强化学习让模型按当前问题动态组合 Text-to-SQL 工作流，而非为所有查询使用固定流程。 <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/wang26eg.html)</sub>
- [OmniSQL](docs/papers.md#p38) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 自动合成包含数据库、问句、SQL 和推理过程的 250 万条训练样本，并训练开源 OmniSQL 模型。 <sub>[PVLDB&nbsp;2025](https://doi.org/10.14778/3749646.3749723)</sub>
- [OpenSQL](docs/papers.md#p39) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将少量问句—SQL 对扩展为表列选择、查询推理和候选比较的中间监督，训练开源查询模型。 <sub>[PVLDB&nbsp;2026](https://doi.org/10.14778/3801059.3801074)</sub>
- [STaR-SQL](docs/papers.md#p40) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用正确的推理轨迹训练生成器，再训练验证器筛选结果。 <sub>[ACL&nbsp;2025](https://aclanthology.org/2025.acl-long.1187/)</sub>
- [Text-to-SQL Survey](docs/papers.md#p47) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从提示设计和模型微调两条路线梳理自然语言查询方法。 <sub>[ACM Computing Surveys&nbsp;2025](https://doi.org/10.1145/3737873)</sub>
- [JudgeSQL](docs/papers.md#p50) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按执行结果将候选 SQL 分组，结合评判模型的两两比较与组内候选数量进行加权排序。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1880/)</sub>
- [CAPER](docs/papers.md#p65) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 定位出错的 SQL 子句，为训练和候选排序提供反馈。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.03327)</sub>
- [DiagSQL](docs/papers.md#p66) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过分段奖励和错误共现约束训练 SQL 诊断验证器，区分正确判断与错误理由，输出针对性纠错信息。 <sub>[NeurIPS&nbsp;2026](https://neurips.cc/virtual/2026/poster/155455) · [代码](docs/projects.md#o36)</sub>
- [BIRD-RL](docs/papers.md#p67) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过隔离并复用数据库状态和分阶段强化学习，训练智能体在有状态数据库环境中进行多轮 SQL 调试与生成。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2610.29426)</sub>
- [RefGRPO](docs/papers.md#p68) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 奖励能正确判断自身答案对错的智能体。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.14211)</sub>
- [SWE-SQL](docs/papers.md#p71) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建 BIRD-CRITIC 重现真实 SQL 故障并用测试用例评测修复，同时构造训练环境培养 SQL 调试智能体。 <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · [BIRD-CRITIC](docs/benchmarks.md#b22)</sub>
- [MSI-SQL](docs/papers.md#p73) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 反复生成并验证复杂查询的训练样本，以遮蔽 SQL 补全约束推理，再结合候选一致性选择最终查询。 <sub>[Findings of EMNLP&nbsp;2026](https://aclanthology.org/2026.findings-emnlp.2390/)</sub>
- [TSSDA](docs/papers.md#p81) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 根据时序 SQL 的语法和语义约束自主生成多样化问句—SQL 数据，构建 TERN 评测基准。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.02132) · [TERN](docs/benchmarks.md#b17)</sub>
- [XiYan-SQL](docs/projects.md#o03) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从不同路径生成 SQL，用执行反馈修订并选出候选。 <sub>[GitHub](https://github.com/XGenerationLab/XiYan-SQL)</sub>
- [SQLCoder](docs/projects.md#o06) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将自然语言问题与库表结构转换成 SQL。 <sub>[GitHub](https://github.com/defog-ai/sqlcoder)</sub>
- [MARS-SQL](docs/projects.md#o16) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 训练模型执行试探查询，根据数据库返回的结果调整后续 SQL。 <sub>[GitHub](https://github.com/YangHaolin0526/MARS-SQL)</sub>
- [SquRL](docs/projects.md#o27) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 训练小模型按问题选择解析、生成和优化组件。 <sub>[GitHub](https://github.com/Satissss/SquRL)</sub>
- [DiagSQL](docs/projects.md#o36) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 结合表结构和执行反馈诊断 SQL 语义错误，给出供改写使用的理由。 <sub>[GitHub](https://github.com/MrBlankness/DiagSQL)</sub>
- [Awesome Text2SQL](docs/resources.md#w16) — 按模型路线查找自然语言转 SQL 的教程和论文。 <sub>[GitHub](https://github.com/eosphoros-ai/Awesome-Text2SQL)</sub>
- [Awesome-LLM-based-Text2SQL](docs/resources.md#w17) — 按上下文学习与微调方法检索论文、数据集和项目。 <sub>[GitHub](https://github.com/DEEP-PolyU/Awesome-LLM-based-Text2SQL)</sub>

<a id="tag-candidate-search"></a>

### 查询搜索与候选选择 · 13

如何探索多条查询路径，并依据评分或执行结果选出候选 SQL？ [主题详情](docs/topics/query-generation.md#candidate-search)

- [PICARD](docs/papers.md#p06) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 逐步解析生成中的 SQL，提前排除语法错误和无效字段。 <sub>[EMNLP&nbsp;2021](https://aclanthology.org/2021.emnlp-main.779/)</sub>
- [Alpha-SQL](docs/papers.md#p25) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在不微调模型的条件下，用蒙特卡洛树搜索探索 SQL 构造路径，并根据候选执行结果评估查询。 <sub>[ICML&nbsp;2025](https://proceedings.mlr.press/v267/li25dt.html)</sub>
- [MARS-SQL](docs/papers.md#p31) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将表列匹配、SQL 生成和候选验证分配给三个智能体，并通过多轮强化学习训练生成智能体利用执行反馈。 <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/yang26dh.html) · [代码](docs/projects.md#o16)</sub>
- [OpenSQL](docs/papers.md#p39) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将少量问句—SQL 对扩展为表列选择、查询推理和候选比较的中间监督，训练开源查询模型。 <sub>[PVLDB&nbsp;2026](https://doi.org/10.14778/3801059.3801074)</sub>
- [STaR-SQL](docs/papers.md#p40) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用正确的推理轨迹训练生成器，再训练验证器筛选结果。 <sub>[ACL&nbsp;2025](https://aclanthology.org/2025.acl-long.1187/)</sub>
- [JudgeSQL](docs/papers.md#p50) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按执行结果将候选 SQL 分组，结合评判模型的两两比较与组内候选数量进行加权排序。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1880/)</sub>
- [ReFoRCE](docs/papers.md#p54) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 压缩大型数据库结构，并行生成和修订 SQL，以执行结果投票；对不确定的候选再主动探查字段。 <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2502.00675)</sub>
- [CHESS](docs/papers.md#p55) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将值与字段说明检索、表列筛选、候选 SQL 生成和自然语言测试交给四类智能体协作完成。 <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2405.16755)</sub>
- [CAPER](docs/papers.md#p65) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 定位出错的 SQL 子句，为训练和候选排序提供反馈。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.03327)</sub>
- [MSI-SQL](docs/papers.md#p73) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 反复生成并验证复杂查询的训练样本，以遮蔽 SQL 补全约束推理，再结合候选一致性选择最终查询。 <sub>[Findings of EMNLP&nbsp;2026](https://aclanthology.org/2026.findings-emnlp.2390/)</sub>
- [XiYan-SQL](docs/projects.md#o03) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从不同路径生成 SQL，用执行反馈修订并选出候选。 <sub>[GitHub](https://github.com/XGenerationLab/XiYan-SQL)</sub>
- [MARS-SQL](docs/projects.md#o16) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 训练模型执行试探查询，根据数据库返回的结果调整后续 SQL。 <sub>[GitHub](https://github.com/YangHaolin0526/MARS-SQL)</sub>
- [APEX-SQL](docs/projects.md#o26) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将问题拆成计算步骤，并行探查候选表，用实际取值和报错修订 SQL。 <sub>[GitHub](https://github.com/Tencent/APEX-SQL-Project)</sub>

[查看全部相关资料](docs/topics/query-generation.md) · [↑ 返回目录](#top)

<a id="agentic-analytics"></a>

## <img src="assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 自主执行与数据分析

<a id="tag-orchestration"></a>

### 任务规划与智能体编排 · 26

如何拆解目标、分配工作，并根据反馈决定下一步行动？ [主题详情](docs/topics/agentic-analytics.md#orchestration)

- [Spider 2.0](docs/papers.md#p13) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在企业项目环境中查阅文档、处理 SQL 方言并运行多步查询。 <sub>[ICLR&nbsp;2025](https://proceedings.iclr.cc/paper_files/paper/2025/hash/46c10f6c8ea5aa6f267bcdabcb123f97-Abstract-Conference.html) · [评测](docs/benchmarks.md#b06)</sub>
- [Data Agent Benchmark](docs/papers.md#p15) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 评测智能体能否跨异构数据库和文本整合分散、不一致的数据，给出完整答案。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1872/) · [代码](docs/projects.md#o30) · [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08)</sub>
- [MARS-SQL](docs/papers.md#p31) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将表列匹配、SQL 生成和候选验证分配给三个智能体，并通过多轮强化学习训练生成智能体利用执行反馈。 <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/yang26dh.html) · [代码](docs/projects.md#o16)</sub>
- [SquRL](docs/papers.md#p32) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过强化学习让模型按当前问题动态组合 Text-to-SQL 工作流，而非为所有查询使用固定流程。 <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/wang26eg.html)</sub>
- [PASCAL](docs/papers.md#p33) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按信息缺口和交互成本决定查库、翻文档或追问用户。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.465/)</sub>
- [AgentSM](docs/papers.md#p42) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将历史探索、执行和验证轨迹整理为可复用的结构化程序，指导后续查询，减少重复试查。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2601.15709)</sub>
- [DocETL](docs/papers.md#p43) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 自动重写复杂文档处理流程，并用样本文档和任务专用检查标准选择更准确的拆分、分块及汇总方案。 <sub>[PVLDB&nbsp;2025](https://doi.org/10.14778/3746405.3746426) · [代码](docs/projects.md#o13)</sub>
- [AutoPrep](docs/papers.md#p44) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 根据目标问题派生字段、统一格式，生成可直接分析的表。 <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf)</sub>
- [DataLab](docs/papers.md#p51) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以可编辑计算笔记本统一数据准备、查询和制图，通过企业知识与智能体间的信息共享贯通 BI 工作流。 <sub>[ICDE&nbsp;2025](https://doi.org/10.1109/ICDE65448.2025.00326)</sub>
- [Analytic Agent](docs/papers.md#p52) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过已有分析 API 查询指标，沿用企业的访问权限。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2605.21027)</sub>
- [MAC-SQL](docs/papers.md#p56) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 分工完成表列筛选、子查询生成和执行纠错。 <sub>[COLING&nbsp;2025](https://aclanthology.org/2025.coling-main.36/)</sub>
- [D-Bot](docs/papers.md#p57) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从数据库诊断文档提取知识，检索相关工具，并通过树搜索和智能体协作定位告警根因、生成处理建议。 <sub>[PVLDB&nbsp;2024](https://doi.org/10.14778/3675034.3675043)</sub>
- [ByteDance Data Agent](docs/papers.md#p59) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以证据、计划、结果三类契约约束大数据诊断与分析，并用 Pacta 领域语言和确定性编译器生成受业务语义约束的 SQL。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.10222)</sub>
- [Rethinking Decomposition](docs/papers.md#p64) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在控制输入和验证流程的试点实验中，比较直接生成与任务分解，未观察到分解带来的显著准确率提升。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.38183)</sub>
- [QwenPaw-Data](docs/papers.md#p74) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用 DataBridge 组织数据证据、Skill-Hub 沉淀专家方法、Host 执行分析并保存产物，将反馈持续转化为可复用知识。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.11019)</sub>
- [PExA](docs/papers.md#p77) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把复杂查询拆成可并行验证的小问题，再合成完整 SQL。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-short.48/)</sub>
- [A Survey of Data Agents](docs/papers.md#p83) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从人和智能体各自承担的决策与执行责任，理解六级自主性。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2510.23587)</sub>
- [Data Agents: Levels, State of the Art, and Open Problems](docs/papers.md#p84) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以 L0–L5 自主等级梳理数据管理、准备和分析系统，解释从固定流程执行到自主编排的关键变化。 <sub>[SIGMOD&nbsp;2026](https://arxiv.org/abs/2602.04261)</sub>
- [Data Agent Kit](docs/reports.md#i17) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 将支付欺诈分析从一次性笔记本转成每日运行的复核流程。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit)</sub>
- [QueryGPT](docs/reports.md#i24) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 <sub>[Uber](https://www.uber.com/us/en/blog/query-gpt/)</sub>
- [Warehouse Data Access](docs/reports.md#i25) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 根据访问目的和数据所有方的规则决定是否允许预览。 <sub>[Meta](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/)</sub>
- [Building Effective Agents](docs/reports.md#i26) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 根据谁决定下一步，区分固定工作流和自主智能体。 <sub>[Anthropic](https://www.anthropic.com/engineering/building-effective-agents)</sub>
- [DB-GPT](docs/projects.md#o01) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将版本化的指标定义与可复用的分析流程结合，保留查询和结果表。 <sub>[GitHub](https://github.com/eosphoros-ai/DB-GPT)</sub>
- [MARS-SQL](docs/projects.md#o16) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 训练模型执行试探查询，根据数据库返回的结果调整后续 SQL。 <sub>[GitHub](https://github.com/YangHaolin0526/MARS-SQL)</sub>
- [SquRL](docs/projects.md#o27) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 训练小模型按问题选择解析、生成和优化组件。 <sub>[GitHub](https://github.com/Satissss/SquRL)</sub>
- [Spider 2.0](docs/benchmarks.md#b06) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用企业数据库、项目代码和文档考查字段定位、方言适配和查询执行。 <sub>[原文](https://spider2-sql.github.io/)</sub>

<a id="tag-exploration"></a>

### 工具调用与数据探索 · 31

如何通过试探查询、代码或 API 调用查明数据结构与实际内容？ [主题详情](docs/topics/agentic-analytics.md#exploration)

- [StructGPT](docs/papers.md#p09) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按需读取图谱、表格和数据库，逐步收集回答问题所需的证据。 <sub>[EMNLP&nbsp;2023](https://aclanthology.org/2023.emnlp-main.574/)</sub>
- [SDE-SQL](docs/papers.md#p28) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 不依赖预设问句—SQL 示例，主动执行 SQL 探针，获取真实取值和字段信息并逐步修订查询。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.116/)</sub>
- [SQL-TRAIL](docs/papers.md#p29) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过多轮强化学习训练模型主动查库、依据执行反馈纠错，并按问题难度调整探索轮数。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1677/)</sub>
- [MARS-SQL](docs/papers.md#p31) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将表列匹配、SQL 生成和候选验证分配给三个智能体，并通过多轮强化学习训练生成智能体利用执行反馈。 <sub>[ICML&nbsp;2026](https://proceedings.mlr.press/v306/yang26dh.html) · [代码](docs/projects.md#o16)</sub>
- [PASCAL](docs/papers.md#p33) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按信息缺口和交互成本决定查库、翻文档或追问用户。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.465/)</sub>
- [PV-SQL](docs/papers.md#p34) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 先执行 SQL 探针核实字段和取值，再用规则生成的约束清单逐项检查、修订查询。 <sub>[Findings of ACL&nbsp;2026](https://aclanthology.org/2026.findings-acl.1286/)</sub>
- [MERIT](docs/papers.md#p41) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过强化学习优化双层记忆检索，在任务开始时寻找历史策略，每轮操作前再检索相关经验。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1986/) · [代码](docs/projects.md#o29)</sub>
- [AgentSM](docs/papers.md#p42) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将历史探索、执行和验证轨迹整理为可复用的结构化程序，指导后续查询，减少重复试查。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2601.15709)</sub>
- [ReAcTable](docs/papers.md#p46) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 根据中间表选择执行 SQL 或 Python，逐步变换数据并回答表格问题。 <sub>[PVLDB&nbsp;2024](https://www.vldb.org/pvldb/vol17/p1981-zhang.pdf)</sub>
- [Holmes-SQL](docs/papers.md#p49) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过多轮 SQL 查证虚构案件，评估证据收集与推理。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1267/)</sub>
- [ReFoRCE](docs/papers.md#p54) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 压缩大型数据库结构，并行生成和修订 SQL，以执行结果投票；对不确定的候选再主动探查字段。 <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2502.00675)</sub>
- [SQL Tool Ablation](docs/papers.md#p63) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用只读替代工具保留字段信息但移除 SQL 翻译功能，分离工具的执行贡献和信息获取贡献。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.41327)</sub>
- [BIRD-RL](docs/papers.md#p67) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过隔离并复用数据库状态和分阶段强化学习，训练智能体在有状态数据库环境中进行多轮 SQL 调试与生成。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2610.29426)</sub>
- [SWE-SQL](docs/papers.md#p71) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建 BIRD-CRITIC 重现真实 SQL 故障并用测试用例评测修复，同时构造训练环境培养 SQL 调试智能体。 <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · [BIRD-CRITIC](docs/benchmarks.md#b22)</sub>
- [DevRev NL2SQL](docs/papers.md#p75) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建嵌套企业 Schema 评测，并通过按需元数据检索、连接与聚合粒度检查及错误修复控制单候选 SQL 生成成本。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2609.04641) · [评测](docs/benchmarks.md#b20)</sub>
- [APEX-SQL](docs/papers.md#p76) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用逻辑计划提出数据假设，并行探查真实字段与关联关系，再按探查结果和操作检查规则生成、修订 SQL。 <sub>[KDD&nbsp;2026](https://doi.org/10.1145/3770855.3818075) · [代码](docs/projects.md#o26)</sub>
- [PExA](docs/papers.md#p77) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把复杂查询拆成可并行验证的小问题，再合成完整 SQL。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-short.48/)</sub>
- [Fabric Data Agent](docs/reports.md#i05) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 限定可查询的数据源，配置 SQL 示例和预设 DAX 查询。 <sub>[Microsoft](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)</sub>
- [AIP Analyst](docs/reports.md#i07) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 沿本体关系查找对象，对对象集进行分组和汇总。 <sub>[Palantir](https://www.palantir.com/docs/foundry/aip-analyst/capabilities)</sub>
- [DB-GPT](docs/projects.md#o01) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将版本化的指标定义与可复用的分析流程结合，保留查询和结果表。 <sub>[GitHub](https://github.com/eosphoros-ai/DB-GPT)</sub>
- [Dataherald](docs/projects.md#o04) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按问题检索表描述和示例查询，在试运行后修订 SQL。 <sub>[GitHub](https://github.com/Dataherald/dataherald)</sub>
- [Vanna（原仓库已归档）](docs/projects.md#o05) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据用户组控制工具访问，支持查询结果导出和绘图。 <sub>[GitHub](https://github.com/vanna-ai/vanna)</sub>
- [LangChain SQLDatabaseToolkit](docs/projects.md#o10) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 提供列出表、查看结构、检查 SQL 和执行查询四种工具。 <sub>[GitHub](https://github.com/langchain-ai/langchain)</sub>
- [BIRD-INTERACT](docs/projects.md#o14) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 提供对话和自主探索两种模式，可在关联任务间保留数据库改动。 <sub>[GitHub](https://github.com/bird-bench/BIRD-Interact)</sub>
- [MARS-SQL](docs/projects.md#o16) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 训练模型执行试探查询，根据数据库返回的结果调整后续 SQL。 <sub>[GitHub](https://github.com/YangHaolin0526/MARS-SQL)</sub>
- [MCP Toolbox for Databases](docs/projects.md#o25) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 把数据库连接和参数化查询封装成可复用的工具。 <sub>[GitHub](https://github.com/googleapis/mcp-toolbox)</sub>
- [APEX-SQL](docs/projects.md#o26) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将问题拆成计算步骤，并行探查候选表，用实际取值和报错修订 SQL。 <sub>[GitHub](https://github.com/Tencent/APEX-SQL-Project)</sub>
- [Data Formulator](docs/projects.md#o34) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 在同一分析步骤上尝试不同的数据转换，并排比较图表。 <sub>[GitHub](https://github.com/microsoft/data-formulator)</sub>
- [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 测试智能体能否跨库对齐关联键、提取文本信息并按业务规则计算答案。 <sub>[GitHub](https://github.com/ucbepic/DataAgentBench)</sub>
- [Argo-Bench](docs/benchmarks.md#b18) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用模拟外卖平台的运营问题评测智能体提交的名单、预测值和看板数据。 <sub>[GitHub](https://github.com/TextQLLabs/Argo-Bench)</sub>
- [DA-Code](docs/benchmarks.md#b24) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在沙箱中测试数据整理、探索分析与建模，分别检查表格、图表和预测结果。 <sub>[GitHub](https://github.com/yiyihum/da-code)</sub>

<a id="tag-interaction"></a>

### 多轮交互与需求澄清 · 17

何时需要追问，如何将用户补充或修正的条件带入后续查询？ [主题详情](docs/topics/agentic-analytics.md#interaction)

- [CoSQL](docs/papers.md#p03) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 收录用户与 SQL 专家澄清需求的多轮对话，评测意图识别、SQL 生成和结果解释。 <sub>[EMNLP-IJCNLP&nbsp;2019](https://aclanthology.org/D19-1204/) · [评测](docs/benchmarks.md#b03)</sub>
- [BIRD-INTERACT](docs/papers.md#p14) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在带知识库和模拟用户的数据库环境中，评测智能体的主动探索、需求澄清及查询与增删改操作。 <sub>[ICLR&nbsp;2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) · [评测](docs/benchmarks.md#b07)</sub>
- [MTSQL-R1](docs/papers.md#p30) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 训练智能体反复生成、执行和修订 SQL，同时借助持久对话记忆核验跨轮意图与条件的一致性。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1563/)</sub>
- [PASCAL](docs/papers.md#p33) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按信息缺口和交互成本决定查库、翻文档或追问用户。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.465/)</sub>
- [RTS](docs/papers.md#p36) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在表列匹配时识别模型不确定的选择，据此决定是否暂停作答或请用户确认。 <sub>[PACMMOD (SIGMOD)&nbsp;2025](https://doi.org/10.1145/3709719)</sub>
- [FINCH 2.0](docs/papers.md#p60) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在多轮金融问答中判断何时写 SQL、追问或拒答。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.14463) · [评测](docs/benchmarks.md#b14)</sub>
- [ABISS](docs/papers.md#p82) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过动态模拟用户评测智能体能否识别歧义或不可回答的问题，选择追问、生成 SQL 或说明无法作答。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.23340) · [评测](docs/benchmarks.md#b16)</sub>
- [Looker Conversational Analytics](docs/reports.md#i04) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 把业务用语映射到 LookML 维度与度量，遇到歧义时抽样或追问。 <sub>[Google Cloud](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview)</sub>
- [AIP Analyst](docs/reports.md#i07) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 沿本体关系查找对象，对对象集进行分组和汇总。 <sub>[Palantir](https://www.palantir.com/docs/foundry/aip-analyst/capabilities)</sub>
- [QueryGPT](docs/reports.md#i24) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 <sub>[Uber](https://www.uber.com/us/en/blog/query-gpt/)</sub>
- [BIRD-INTERACT](docs/projects.md#o14) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 提供对话和自主探索两种模式，可在关联任务间保留数据库改动。 <sub>[GitHub](https://github.com/bird-bench/BIRD-Interact)</sub>
- [DataFoundry](docs/projects.md#o18) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从检查点分支，针对结果表中的选定行列继续追问。 <sub>[GitHub](https://github.com/datagallery-ai/DataAgent)</sub>
- [Data Formulator](docs/projects.md#o34) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 在同一分析步骤上尝试不同的数据转换，并排比较图表。 <sub>[GitHub](https://github.com/microsoft/data-formulator)</sub>
- [CoSQL](docs/benchmarks.md#b03) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 分别按单轮问题和整段对话评测多轮 SQL 生成。 <sub>[原文](https://yale-lily.github.io/cosql)</sub>
- [BIRD-INTERACT](docs/benchmarks.md#b07) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 让智能体向模拟用户澄清需求，再用测试用例核验查询结果和数据库操作。 <sub>[原文](https://bird-interact.github.io/)</sub>
- [FINCH 2.0](docs/benchmarks.md#b14) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用金融对话及其对抗变体测试模型何时应查询、追问或拒答。 <sub>[原文](https://arxiv.org/abs/2612.14463)</sub>
- [ABISS](docs/benchmarks.md#b16) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 允许智能体追问澄清，分别检验可回答问题的 SQL 结果和无法回答时的解释。 <sub>[GitHub](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction)</sub>

<a id="tag-memory"></a>

### 记忆、技能与持续学习 · 12

如何保存和复用已验证的经验、工具操作与用户纠正的信息？ [主题详情](docs/topics/agentic-analytics.md#memory)

- [MTSQL-R1](docs/papers.md#p30) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 训练智能体反复生成、执行和修订 SQL，同时借助持久对话记忆核验跨轮意图与条件的一致性。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1563/)</sub>
- [MERIT](docs/papers.md#p41) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过强化学习优化双层记忆检索，在任务开始时寻找历史策略，每轮操作前再检索相关经验。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1986/) · [代码](docs/projects.md#o29)</sub>
- [AgentSM](docs/papers.md#p42) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将历史探索、执行和验证轨迹整理为可复用的结构化程序，指导后续查询，减少重复试查。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2601.15709)</sub>
- [FDABench2](docs/papers.md#p58) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以连续分析任务评测智能体能否复用分析步骤、学习数据空间知识，并适应数据或业务口径变化。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.16865) · [评测](docs/benchmarks.md#b13)</sub>
- [QwenPaw-Data](docs/papers.md#p74) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用 DataBridge 组织数据证据、Skill-Hub 沉淀专家方法、Host 执行分析并保存产物，将反馈持续转化为可复用知识。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.11019)</sub>
- [TSSDA](docs/papers.md#p81) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 根据时序 SQL 的语法和语义约束自主生成多样化问句—SQL 数据，构建 TERN 评测基准。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.02132) · [TERN](docs/benchmarks.md#b17)</sub>
- [AIP Analyst](docs/reports.md#i07) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 沿本体关系查找对象，对对象集进行分组和汇总。 <sub>[Palantir](https://www.palantir.com/docs/foundry/aip-analyst/capabilities)</sub>
- [OpenAI Data Agent](docs/reports.md#i11) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 追溯建表代码，区分字段相似、统计范围不同的数据表。 <sub>[OpenAI](https://openai.com/index/inside-our-in-house-data-agent/)</sub>
- [DataHub Analytics Agent](docs/reports.md#i22) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在写 SQL 前检索术语、表负责人和数据新鲜度。 <sub>[DataHub](https://datahub.com/blog/datahub-analytics-agent/)</sub>
- [DataHub Analytics Agent](docs/projects.md#o21) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 把对话中确认的指标修订建议写回数据目录。 <sub>[GitHub](https://github.com/datahub-project/analytics-agent)</sub>
- [MERIT](docs/projects.md#o29) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 分别检索历史解题策略和单步工具调用记录，指导多轮 SQL 生成。 <sub>[GitHub](https://github.com/YiboWANG214/MERIT)</sub>
- [FDABench2](docs/benchmarks.md#b13) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用连续分析请求测试智能体能否复用已有步骤并适应业务规则变化。 <sub>[GitHub](https://github.com/fdabench/FDABench2)</sub>

<a id="tag-analytics"></a>

### 业务数据分析与可视化 · 35

如何计算业务指标、解释变化并生成图表或报告？ [主题详情](docs/topics/agentic-analytics.md#analytics)

- [InfiAgent-DABench](docs/papers.md#p11) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在可执行环境中评测智能体能否分析 CSV 文件，并通过统一答案格式自动核对结果。 <sub>[ICML&nbsp;2024](https://proceedings.mlr.press/v235/hu24s.html) · [评测](docs/benchmarks.md#b05)</sub>
- [DataLab](docs/papers.md#p51) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以可编辑计算笔记本统一数据准备、查询和制图，通过企业知识与智能体间的信息共享贯通 BI 工作流。 <sub>[ICDE&nbsp;2025](https://doi.org/10.1109/ICDE65448.2025.00326)</sub>
- [Analytic Agent](docs/papers.md#p52) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过已有分析 API 查询指标，沿用企业的访问权限。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2605.21027)</sub>
- [QwenPaw-Data](docs/papers.md#p74) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用 DataBridge 组织数据证据、Skill-Hub 沉淀专家方法、Host 执行分析并保存产物，将反馈持续转化为可复用知识。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.11019)</sub>
- [UniDataBench](docs/papers.md#p78) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用跨来源合成数据检验分析智能体能否复现真实行业报告中的趋势，并提出能够发现关联、拆解任务和修正代码的 ReActInsight。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1556/) · [评测](docs/benchmarks.md#b21)</sub>
- [Argo-Bench](docs/papers.md#p80) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 模拟企业外卖平台及数据仓库，以隐藏真实状态和模拟决策后果评测智能体的预测、分析及预算分配能力。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2610.02122) · [评测](docs/benchmarks.md#b18)</sub>
- [DA-Code](docs/papers.md#p85) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在可执行项目环境中检查数据整理、图表和机器学习结果。 <sub>[EMNLP&nbsp;2024](https://aclanthology.org/2024.emnlp-main.748/) · [评测](docs/benchmarks.md#b24)</sub>
- [DSAgentBench](docs/papers.md#p86) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 让智能体操作桌面软件完成取数、建模和可视化。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.107/) · [评测](docs/benchmarks.md#b26)</sub>
- [AIP Analyst](docs/reports.md#i07) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 沿本体关系查找对象，对对象集进行分组和汇总。 <sub>[Palantir](https://www.palantir.com/docs/foundry/aip-analyst/capabilities)</sub>
- [OpenAI Data Agent](docs/reports.md#i11) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 追溯建表代码，区分字段相似、统计范围不同的数据表。 <sub>[OpenAI](https://openai.com/index/inside-our-in-house-data-agent/)</sub>
- [Claude Tag](docs/reports.md#i12) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在 Slack 中复用团队分析方法，结合故障记录解释指标波动。 <sub>[Anthropic](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)</sub>
- [Vera](docs/reports.md#i15) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 由业务负责人审核测试题，检查智能体能否选对表和指标定义。 <sub>[DoorDash&nbsp;2026-09-16](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)</sub>
- [Google Data Cloud](docs/reports.md#i20) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 用目录关联指标公式、底表和连接路径，在不同环境部署智能体。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud)</sub>
- [ChatGPT Work](docs/reports.md#i21) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 从指标追问生成团队可编辑、可刷新的分析看板。 <sub>[OpenAI](https://openai.com/index/put-data-to-work/)</sub>
- [DB-GPT](docs/projects.md#o01) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将版本化的指标定义与可复用的分析流程结合，保留查询和结果表。 <sub>[GitHub](https://github.com/eosphoros-ai/DB-GPT)</sub>
- [WrenAI](docs/projects.md#o02) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用 MDL 定义指标与表关系，将逻辑查询转换成目标数据库方言。 <sub>[GitHub](https://github.com/Canner/WrenAI)</sub>
- [Vanna（原仓库已归档）](docs/projects.md#o05) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据用户组控制工具访问，支持查询结果导出和绘图。 <sub>[GitHub](https://github.com/vanna-ai/vanna)</sub>
- [PandasAI](docs/projects.md#o07) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用自然语言查询数据框，借助 DuckDB 和 Python 生成图表。 <sub>[GitHub](https://github.com/Sinaptik-AI/pandas-ai)</sub>
- [DataFoundry](docs/projects.md#o18) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从检查点分支，针对结果表中的选定行列继续追问。 <sub>[GitHub](https://github.com/datagallery-ai/DataAgent)</sub>
- [Datus Agent](docs/projects.md#o19) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从指标库匹配业务问题，缺少适用指标时说明原因。 <sub>[GitHub](https://github.com/Datus-ai/Datus-agent)</sub>
- [nao](docs/projects.md#o20) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 联查数仓与本地文件，生成可分享的交互式报表。 <sub>[GitHub](https://github.com/getnao/nao)</sub>
- [DataHub Analytics Agent](docs/projects.md#o21) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 把对话中确认的指标修订建议写回数据目录。 <sub>[GitHub](https://github.com/datahub-project/analytics-agent)</sub>
- [DeepAnalyze](docs/projects.md#o22) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 对多个 CSV 和 Excel 文件执行数据准备、建模和可视化。 <sub>[GitHub](https://github.com/ruc-datalab/DeepAnalyze)</sub>
- [SQLBot](docs/projects.md#o23) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 补全多轮提问中的分析意图，匹配术语、数据表和查询示例。 <sub>[GitHub](https://github.com/dataease/SQLBot)</sub>
- [Lightdash](docs/projects.md#o24) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 让仪表盘和分析智能体共用 dbt 或 YAML 中的指标定义。 <sub>[GitHub](https://github.com/lightdash/lightdash)</sub>
- [Data Agent Kit](docs/projects.md#o33) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 生成 dbt 转换、BigQuery 查询和可逐步检查的建模笔记本。 <sub>[GitHub](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin)</sub>
- [Data Formulator](docs/projects.md#o34) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 在同一分析步骤上尝试不同的数据转换，并排比较图表。 <sub>[GitHub](https://github.com/microsoft/data-formulator)</sub>
- [InfiAgent-DABench](docs/benchmarks.md#b05) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 要求智能体用 Python 分析 CSV 文件，逐项核对各子问题的答案。 <sub>[GitHub](https://github.com/InfiAgent/InfiAgent)</sub>
- [FDABench2](docs/benchmarks.md#b13) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用连续分析请求测试智能体能否复用已有步骤并适应业务规则变化。 <sub>[GitHub](https://github.com/fdabench/FDABench2)</sub>
- [Argo-Bench](docs/benchmarks.md#b18) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用模拟外卖平台的运营问题评测智能体提交的名单、预测值和看板数据。 <sub>[GitHub](https://github.com/TextQLLabs/Argo-Bench)</sub>
- [UniDataBench](docs/benchmarks.md#b21) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 从合成业务数据中提取分析结论，按其与参考结论的匹配程度评分。 <sub>[原文](https://aclanthology.org/2026.acl-long.1556/)</sub>
- [DA-Code](docs/benchmarks.md#b24) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在沙箱中测试数据整理、探索分析与建模，分别检查表格、图表和预测结果。 <sub>[GitHub](https://github.com/yiyihum/da-code)</sub>
- [DABstep](docs/benchmarks.md#b25) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 结合支付记录、费率规则和手册，计算手续费与欺诈率。 <sub>[原文](https://huggingface.co/blog/dabstep)</sub>
- [DSAgentBench](docs/benchmarks.md#b26) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 让智能体操作 Ubuntu 桌面完成数据科学任务，按文件、数值或模型表现评分。 <sub>[GitHub](https://github.com/vis-nlp/DSAgentBench)</sub>
- [Analytics Agent Articles](docs/resources.md#w09) — 按团队和工程问题查找企业分析智能体的实践文章。 <sub>[GitHub](https://github.com/GetCassis/analytics-agent-articles)</sub>

<a id="tag-multi-source"></a>

### 多源与混合数据分析 · 16

如何对齐多个数据库、文档和其他数据源中的实体与证据？ [主题详情](docs/topics/agentic-analytics.md#multi-source)

- [Data Agent Benchmark](docs/papers.md#p15) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 评测智能体能否跨异构数据库和文本整合分散、不一致的数据，给出完整答案。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1872/) · [代码](docs/projects.md#o30) · [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08)</sub>
- [FDABench2](docs/papers.md#p58) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以连续分析任务评测智能体能否复用分析步骤、学习数据空间知识，并适应数据或业务口径变化。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.16865) · [评测](docs/benchmarks.md#b13)</sub>
- [UniDataBench](docs/papers.md#p78) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用跨来源合成数据检验分析智能体能否复现真实行业报告中的趋势，并提出能够发现关联、拆解任务和修正代码的 ReActInsight。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1556/) · [评测](docs/benchmarks.md#b21)</sub>
- [DataSpace](docs/papers.md#p79) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从数据库、文档、文件和视频中取证，提交完整的 CSV 结果表。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2608.03451) · [代码](docs/projects.md#o31) · [评测](docs/benchmarks.md#b19)</sub>
- [Fabric Data Agent](docs/reports.md#i05) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 限定可查询的数据源，配置 SQL 示例和预设 DAX 查询。 <sub>[Microsoft](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)</sub>
- [ChatGPT Work](docs/reports.md#i21) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 从指标追问生成团队可编辑、可刷新的分析看板。 <sub>[OpenAI](https://openai.com/index/put-data-to-work/)</sub>
- [MindsHub](docs/projects.md#o08) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将计算下推到各数据源，在本地合并跨库结果。 <sub>[GitHub](https://github.com/mindsdb/mindshub)</sub>
- [LlamaIndex](docs/projects.md#o09) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按问题检索相关表，再用查询得到的实体检索文档。 <sub>[GitHub](https://github.com/run-llama/llama_index)</sub>
- [DataFoundry](docs/projects.md#o18) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从检查点分支，针对结果表中的选定行列继续追问。 <sub>[GitHub](https://github.com/datagallery-ai/DataAgent)</sub>
- [DeepAnalyze](docs/projects.md#o22) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 对多个 CSV 和 Excel 文件执行数据准备、建模和可视化。 <sub>[GitHub](https://github.com/ruc-datalab/DeepAnalyze)</sub>
- [DataAgentBench](docs/projects.md#o30) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用只读查询和 Python 处理跨库问题，按各题规则校验答案。 <sub>[GitHub](https://github.com/ucbepic/DataAgentBench)</sub>
- [DataSpace](docs/projects.md#o31) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按类型、单位和精度对齐 CSV 列，再核对各行内容及重复次数。 <sub>[GitHub](https://github.com/HKUSTDial/DataSpace)</sub>
- [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 测试智能体能否跨库对齐关联键、提取文本信息并按业务规则计算答案。 <sub>[GitHub](https://github.com/ucbepic/DataAgentBench)</sub>
- [DataSpace](docs/benchmarks.md#b19) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 要求智能体整合数据库与多种文件，逐行核对结果表及重复次数。 <sub>[原文](https://huggingface.co/datasets/HKUSTDial/DataSpace)</sub>
- [UniDataBench](docs/benchmarks.md#b21) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 从合成业务数据中提取分析结论，按其与参考结论的匹配程度评分。 <sub>[原文](https://aclanthology.org/2026.acl-long.1556/)</sub>
- [DABstep](docs/benchmarks.md#b25) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 结合支付记录、费率规则和手册，计算手续费与欺诈率。 <sub>[原文](https://huggingface.co/blog/dabstep)</sub>

<a id="tag-data-science"></a>

### 自动化数据科学与建模 · 11

智能体如何完成统计分析、特征构建、模型训练和实验比较？ [主题详情](docs/topics/agentic-analytics.md#data-science)

- [InfiAgent-DABench](docs/papers.md#p11) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在可执行环境中评测智能体能否分析 CSV 文件，并通过统一答案格式自动核对结果。 <sub>[ICML&nbsp;2024](https://proceedings.mlr.press/v235/hu24s.html) · [评测](docs/benchmarks.md#b05)</sub>
- [Argo-Bench](docs/papers.md#p80) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 模拟企业外卖平台及数据仓库，以隐藏真实状态和模拟决策后果评测智能体的预测、分析及预算分配能力。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2610.02122) · [评测](docs/benchmarks.md#b18)</sub>
- [DA-Code](docs/papers.md#p85) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在可执行项目环境中检查数据整理、图表和机器学习结果。 <sub>[EMNLP&nbsp;2024](https://aclanthology.org/2024.emnlp-main.748/) · [评测](docs/benchmarks.md#b24)</sub>
- [DSAgentBench](docs/papers.md#p86) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 让智能体操作桌面软件完成取数、建模和可视化。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.107/) · [评测](docs/benchmarks.md#b26)</sub>
- [Data Agent Kit](docs/reports.md#i17) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 将支付欺诈分析从一次性笔记本转成每日运行的复核流程。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit)</sub>
- [DeepAnalyze](docs/projects.md#o22) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 对多个 CSV 和 Excel 文件执行数据准备、建模和可视化。 <sub>[GitHub](https://github.com/ruc-datalab/DeepAnalyze)</sub>
- [Data Agent Kit](docs/projects.md#o33) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 生成 dbt 转换、BigQuery 查询和可逐步检查的建模笔记本。 <sub>[GitHub](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin)</sub>
- [InfiAgent-DABench](docs/benchmarks.md#b05) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 要求智能体用 Python 分析 CSV 文件，逐项核对各子问题的答案。 <sub>[GitHub](https://github.com/InfiAgent/InfiAgent)</sub>
- [Argo-Bench](docs/benchmarks.md#b18) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用模拟外卖平台的运营问题评测智能体提交的名单、预测值和看板数据。 <sub>[GitHub](https://github.com/TextQLLabs/Argo-Bench)</sub>
- [DA-Code](docs/benchmarks.md#b24) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在沙箱中测试数据整理、探索分析与建模，分别检查表格、图表和预测结果。 <sub>[GitHub](https://github.com/yiyihum/da-code)</sub>
- [DSAgentBench](docs/benchmarks.md#b26) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 让智能体操作 Ubuntu 桌面完成数据科学任务，按文件、数值或模型表现评分。 <sub>[GitHub](https://github.com/vis-nlp/DSAgentBench)</sub>

[查看全部相关资料](docs/topics/agentic-analytics.md) · [↑ 返回目录](#top)

<a id="reliability"></a>

## <img src="assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信性、安全性与评测

<a id="tag-verification"></a>

### 查询与结果验证 · 23

如何判断一条查询及其结果是否满足用户要求，并有数据支持？ [主题详情](docs/topics/reliability.md#verification)

- [MTSQL-R1](docs/papers.md#p30) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 训练智能体反复生成、执行和修订 SQL，同时借助持久对话记忆核验跨轮意图与条件的一致性。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1563/)</sub>
- [PV-SQL](docs/papers.md#p34) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 先执行 SQL 探针核实字段和取值，再用规则生成的约束清单逐项检查、修订查询。 <sub>[Findings of ACL&nbsp;2026](https://aclanthology.org/2026.findings-acl.1286/)</sub>
- [GBV-SQL](docs/papers.md#p35) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把生成的 SQL 译回自然语言，检查是否偏离原意。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.837/)</sub>
- [ROSE](docs/papers.md#p37) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 先依据用户意图判断 SQL 是否正确，再用参考查询反驳或复核判断，识别歧义与参考答案错误。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.257/)</sub>
- [Holmes-SQL](docs/papers.md#p49) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过多轮 SQL 查证虚构案件，评估证据收集与推理。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1267/)</sub>
- [JudgeSQL](docs/papers.md#p50) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按执行结果将候选 SQL 分组，结合评判模型的两两比较与组内候选数量进行加权排序。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1880/)</sub>
- [CHESS](docs/papers.md#p55) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将值与字段说明检索、表列筛选、候选 SQL 生成和自然语言测试交给四类智能体协作完成。 <sub>[arXiv&nbsp;2024](https://arxiv.org/abs/2405.16755)</sub>
- [ByteDance Data Agent](docs/papers.md#p59) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以证据、计划、结果三类契约约束大数据诊断与分析，并用 Pacta 领域语言和确定性编译器生成受业务语义约束的 SQL。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.10222)</sub>
- [GEX](docs/papers.md#p61) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 提出 GEX 指标，通过检查检索证据及重映射后的执行结果，识别依赖隐藏库表或旧标识符的正确查询。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.11688)</sub>
- [SQLConsensus](docs/papers.md#p62) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合执行结果和子句结构的一致性，筛出需要人工复查的查询。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.05176)</sub>
- [CAPER](docs/papers.md#p65) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 定位出错的 SQL 子句，为训练和候选排序提供反馈。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.03327)</sub>
- [DiagSQL](docs/papers.md#p66) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过分段奖励和错误共现约束训练 SQL 诊断验证器，区分正确判断与错误理由，输出针对性纠错信息。 <sub>[NeurIPS&nbsp;2026](https://neurips.cc/virtual/2026/poster/155455) · [代码](docs/projects.md#o36)</sub>
- [SQLens](docs/papers.md#p70) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合数据库和语言模型提供的错误信号，定位语法正确但语义有误的 SQL 子句，并指导逐步修正。 <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html)</sub>
- [PARROT](docs/papers.md#p72) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 检查 SQL 跨方言迁移后能否执行并保持结果一致。 <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2509.23338) · [评测](docs/benchmarks.md#b23)</sub>
- [APEX-SQL](docs/papers.md#p76) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用逻辑计划提出数据假设，并行探查真实字段与关联关系，再按探查结果和操作检查规则生成、修订 SQL。 <sub>[KDD&nbsp;2026](https://doi.org/10.1145/3770855.3818075) · [代码](docs/projects.md#o26)</sub>
- [PExA](docs/papers.md#p77) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把复杂查询拆成可并行验证的小问题，再合成完整 SQL。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-short.48/)</sub>
- [Cortex Analyst Evaluations](docs/reports.md#i09) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 评测前移除待测试的示例，修改语义视图后复测同一批问题。 <sub>[Snowflake](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations)</sub>
- [Data Agent Simulation](docs/reports.md#i19) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 模拟口径冲突与重复数据，检查测试题能否识别常见错误。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents)</sub>
- [LangChain SQLDatabaseToolkit](docs/projects.md#o10) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 提供列出表、查看结构、检查 SQL 和执行查询四种工具。 <sub>[GitHub](https://github.com/langchain-ai/langchain)</sub>
- [Datus Agent](docs/projects.md#o19) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从指标库匹配业务问题，缺少适用指标时说明原因。 <sub>[GitHub](https://github.com/Datus-ai/Datus-agent)</sub>
- [APEX-SQL](docs/projects.md#o26) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 将问题拆成计算步骤，并行探查候选表，用实际取值和报错修订 SQL。 <sub>[GitHub](https://github.com/Tencent/APEX-SQL-Project)</sub>
- [Data Agent MNIST](docs/projects.md#o32) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 在自有数仓快照上比较智能体回答，用多个模型交叉评分。 <sub>[GitHub](https://github.com/ClickHouse/data-agent-mnist)</sub>
- [DiagSQL](docs/projects.md#o36) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 结合表结构和执行反馈诊断 SQL 语义错误，给出供改写使用的理由。 <sub>[GitHub](https://github.com/MrBlankness/DiagSQL)</sub>

<a id="tag-uncertainty"></a>

### 置信度估计与不确定性处理 · 8

如何识别证据不足或问题含糊的情况，决定补查、追问还是拒答？ [主题详情](docs/topics/reliability.md#uncertainty)

- [RTS](docs/papers.md#p36) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在表列匹配时识别模型不确定的选择，据此决定是否暂停作答或请用户确认。 <sub>[PACMMOD (SIGMOD)&nbsp;2025](https://doi.org/10.1145/3709719)</sub>
- [FINCH 2.0](docs/papers.md#p60) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在多轮金融问答中判断何时写 SQL、追问或拒答。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.14463) · [评测](docs/benchmarks.md#b14)</sub>
- [SQLConsensus](docs/papers.md#p62) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合执行结果和子句结构的一致性，筛出需要人工复查的查询。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.05176)</sub>
- [RefGRPO](docs/papers.md#p68) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 奖励能正确判断自身答案对错的智能体。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.14211)</sub>
- [ABISS](docs/papers.md#p82) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过动态模拟用户评测智能体能否识别歧义或不可回答的问题，选择追问、生成 SQL 或说明无法作答。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.23340) · [评测](docs/benchmarks.md#b16)</sub>
- [Data Agent Simulation](docs/reports.md#i19) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 模拟口径冲突与重复数据，检查测试题能否识别常见错误。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents)</sub>
- [FINCH 2.0](docs/benchmarks.md#b14) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用金融对话及其对抗变体测试模型何时应查询、追问或拒答。 <sub>[原文](https://arxiv.org/abs/2612.14463)</sub>
- [ABISS](docs/benchmarks.md#b16) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 允许智能体追问澄清，分别检验可回答问题的 SQL 结果和无法回答时的解释。 <sub>[GitHub](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction)</sub>

<a id="tag-debugging"></a>

### 错误诊断与修复 · 18

如何定位错误的连接、遗漏的条件或执行故障，并验证修复是否有效？ [主题详情](docs/topics/reliability.md#debugging)

- [InfiAgent-DABench](docs/papers.md#p11) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在可执行环境中评测智能体能否分析 CSV 文件，并通过统一答案格式自动核对结果。 <sub>[ICML&nbsp;2024](https://proceedings.mlr.press/v235/hu24s.html) · [评测](docs/benchmarks.md#b05)</sub>
- [QBridge](docs/papers.md#p27) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过 Gold Query 将用户问题改写为与 SQL 对齐的中间表示，再用执行和语义反馈核验、修订查询。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.402/)</sub>
- [SDE-SQL](docs/papers.md#p28) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 不依赖预设问句—SQL 示例，主动执行 SQL 探针，获取真实取值和字段信息并逐步修订查询。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.116/)</sub>
- [PV-SQL](docs/papers.md#p34) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 先执行 SQL 探针核实字段和取值，再用规则生成的约束清单逐项检查、修订查询。 <sub>[Findings of ACL&nbsp;2026](https://aclanthology.org/2026.findings-acl.1286/)</sub>
- [GBV-SQL](docs/papers.md#p35) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把生成的 SQL 译回自然语言，检查是否偏离原意。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.837/)</sub>
- [ReFoRCE](docs/papers.md#p54) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 压缩大型数据库结构，并行生成和修订 SQL，以执行结果投票；对不确定的候选再主动探查字段。 <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2502.00675)</sub>
- [MAC-SQL](docs/papers.md#p56) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 分工完成表列筛选、子查询生成和执行纠错。 <sub>[COLING&nbsp;2025](https://aclanthology.org/2025.coling-main.36/)</sub>
- [CAPER](docs/papers.md#p65) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 定位出错的 SQL 子句，为训练和候选排序提供反馈。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2606.03327)</sub>
- [DiagSQL](docs/papers.md#p66) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过分段奖励和错误共现约束训练 SQL 诊断验证器，区分正确判断与错误理由，输出针对性纠错信息。 <sub>[NeurIPS&nbsp;2026](https://neurips.cc/virtual/2026/poster/155455) · [代码](docs/projects.md#o36)</sub>
- [BIRD-RL](docs/papers.md#p67) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过隔离并复用数据库状态和分阶段强化学习，训练智能体在有状态数据库环境中进行多轮 SQL 调试与生成。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2610.29426)</sub>
- [SQLens](docs/papers.md#p70) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 结合数据库和语言模型提供的错误信号，定位语法正确但语义有误的 SQL 子句，并指导逐步修正。 <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/c57812dee8acade8c5e385260b2cde28-Abstract-Conference.html)</sub>
- [SWE-SQL](docs/papers.md#p71) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建 BIRD-CRITIC 重现真实 SQL 故障并用测试用例评测修复，同时构造训练环境培养 SQL 调试智能体。 <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · [BIRD-CRITIC](docs/benchmarks.md#b22)</sub>
- [DevRev NL2SQL](docs/papers.md#p75) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建嵌套企业 Schema 评测，并通过按需元数据检索、连接与聚合粒度检查及错误修复控制单候选 SQL 生成成本。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2609.04641) · [评测](docs/benchmarks.md#b20)</sub>
- [Fabric Ontology](docs/reports.md#i06) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 从业务实体定位底层表，在运行记录中排查映射错误。 <sub>[Microsoft](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources)</sub>
- [OpenAI Data Agent](docs/reports.md#i11) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 追溯建表代码，区分字段相似、统计范围不同的数据表。 <sub>[OpenAI](https://openai.com/index/inside-our-in-house-data-agent/)</sub>
- [PandasAI](docs/projects.md#o07) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用自然语言查询数据框，借助 DuckDB 和 Python 生成图表。 <sub>[GitHub](https://github.com/Sinaptik-AI/pandas-ai)</sub>
- [DiagSQL](docs/projects.md#o36) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 结合表结构和执行反馈诊断 SQL 语义错误，给出供改写使用的理由。 <sub>[GitHub](https://github.com/MrBlankness/DiagSQL)</sub>
- [BIRD-CRITIC](docs/benchmarks.md#b22) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 根据问题描述修复 SQL，逐题检查查询结果、数据库状态或执行计划。 <sub>[GitHub](https://github.com/bird-bench/BIRD-CRITIC-1)</sub>

<a id="tag-governance"></a>

### 安全、隐私与数据治理 · 15

如何限制数据和工具访问、保护敏感信息，并审计智能体的操作？ [主题详情](docs/topics/reliability.md#governance)

- [Analytic Agent](docs/papers.md#p52) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过已有分析 API 查询指标，沿用企业的访问权限。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2605.21027)</sub>
- [ByteDance Data Agent](docs/papers.md#p59) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以证据、计划、结果三类契约约束大数据诊断与分析，并用 Pacta 领域语言和确定性编译器生成受业务语义约束的 SQL。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.10222)</sub>
- [FINCH 2.0](docs/papers.md#p60) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在多轮金融问答中判断何时写 SQL、追问或拒答。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.14463) · [评测](docs/benchmarks.md#b14)</sub>
- [CAREFUL](docs/papers.md#p69) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 检验查询是否同时满足权限、并发、业务规则和资源限制。 <sub>[NeurIPS&nbsp;2026](https://neurips.cc/virtual/2026/poster/139633) · [评测](docs/benchmarks.md#b15)</sub>
- [Fabric Data Agent](docs/reports.md#i05) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 限定可查询的数据源，配置 SQL 示例和预设 DAX 查询。 <sub>[Microsoft](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)</sub>
- [OpenAI Data Agent](docs/reports.md#i11) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 追溯建表代码，区分字段相似、统计范围不同的数据表。 <sub>[OpenAI](https://openai.com/index/inside-our-in-house-data-agent/)</sub>
- [Claude Tag](docs/reports.md#i12) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在 Slack 中复用团队分析方法，结合故障记录解释指标波动。 <sub>[Anthropic](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)</sub>
- [BigQuery & Looker](docs/reports.md#i18) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 分开监测运行性能和审计对话，按预计扫描量限制查询。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker)</sub>
- [ChatGPT Work](docs/reports.md#i21) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 从指标追问生成团队可编辑、可刷新的分析看板。 <sub>[OpenAI](https://openai.com/index/put-data-to-work/)</sub>
- [Warehouse Data Access](docs/reports.md#i25) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 根据访问目的和数据所有方的规则决定是否允许预览。 <sub>[Meta](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/)</sub>
- [Vanna（原仓库已归档）](docs/projects.md#o05) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 根据用户组控制工具访问，支持查询结果导出和绘图。 <sub>[GitHub](https://github.com/vanna-ai/vanna)</sub>
- [Cube](docs/projects.md#o12) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 让 BI 工具与智能体共享指标、关联关系和权限规则。 <sub>[GitHub](https://github.com/cube-js/cube)</sub>
- [DataFoundry](docs/projects.md#o18) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 从检查点分支，针对结果表中的选定行列继续追问。 <sub>[GitHub](https://github.com/datagallery-ai/DataAgent)</sub>
- [FINCH 2.0](docs/benchmarks.md#b14) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用金融对话及其对抗变体测试模型何时应查询、追问或拒答。 <sub>[原文](https://arxiv.org/abs/2612.14463)</sub>
- [CAREFUL](docs/benchmarks.md#b15) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在并发更新和权限约束下核对智能体的操作及数据库最终状态。 <sub>[GitHub](https://github.com/haonanw98/careful-bench)</sub>

<a id="tag-efficiency"></a>

### 成本与执行效率 · 15

如何衡量并降低查询延迟、模型调用费用和数据库资源消耗？ [主题详情](docs/topics/reliability.md#efficiency)

- [BIRD](docs/papers.md#p08) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在大型数据库上同时衡量查询结果是否正确、执行是否高效。 <sub>[NeurIPS&nbsp;2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [评测](docs/benchmarks.md#b04)</sub>
- [DAIL-SQL](docs/papers.md#p10) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按问题相似度和 SQL 结构挑选示例，控制提示长度。 <sub>[PVLDB&nbsp;2024](https://doi.org/10.14778/3641204.3641221)</sub>
- [PASCAL](docs/papers.md#p33) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按信息缺口和交互成本决定查库、翻文档或追问用户。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.465/)</sub>
- [LOTUS](docs/papers.md#p45) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 将自然语言条件引入筛选、连接和聚合等语义算子，在单算子统计准确性约束下优化执行成本。 <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p4171-patel.pdf)</sub>
- [Reasoning and Efficiency in Text-to-SQL](docs/papers.md#p48) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按推理能力与资源效率两类研究目标梳理 Text-to-SQL，并比较不同训练、搜索和验证条件下的结果。 <sub>[Electronics&nbsp;2026](https://www.mdpi.com/2079-9292/15/21/5003)</sub>
- [Rethinking Decomposition](docs/papers.md#p64) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在控制输入和验证流程的试点实验中，比较直接生成与任务分解，未观察到分解带来的显著准确率提升。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.38183)</sub>
- [CAREFUL](docs/papers.md#p69) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 检验查询是否同时满足权限、并发、业务规则和资源限制。 <sub>[NeurIPS&nbsp;2026](https://neurips.cc/virtual/2026/poster/139633) · [评测](docs/benchmarks.md#b15)</sub>
- [DevRev NL2SQL](docs/papers.md#p75) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建嵌套企业 Schema 评测，并通过按需元数据检索、连接与聚合粒度检查及错误修复控制单候选 SQL 生成成本。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2609.04641) · [评测](docs/benchmarks.md#b20)</sub>
- [PExA](docs/papers.md#p77) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把复杂查询拆成可并行验证的小问题，再合成完整 SQL。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-short.48/)</sub>
- [Agentic Analytics Benchmark](docs/reports.md#i16) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在合成数仓中比较查询质量、交互轮数、延迟和费用。 <sub>[ClickHouse](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist)</sub>
- [BigQuery & Looker](docs/reports.md#i18) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 分开监测运行性能和审计对话，按预计扫描量限制查询。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker)</sub>
- [Cube](docs/projects.md#o12) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 让 BI 工具与智能体共享指标、关联关系和权限规则。 <sub>[GitHub](https://github.com/cube-js/cube)</sub>
- [DocETL](docs/projects.md#o13) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用提示词和输出字段定义文档处理流程，按质量与成本比较不同方案。 <sub>[GitHub](https://github.com/ucbepic/docetl)</sub>
- [BIRD](docs/benchmarks.md#b04) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 测试模型能否处理格式不一的字段值，并比较有无外部知识提示时的查询结果。 <sub>[原文](https://bird-bench.github.io/)</sub>
- [CAREFUL](docs/benchmarks.md#b15) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在并发更新和权限约束下核对智能体的操作及数据库最终状态。 <sub>[GitHub](https://github.com/haonanw98/careful-bench)</sub>

<a id="tag-evaluation"></a>

### 系统评测与可观测性 · 45

如何设计评测集和评分规则，并在运行中追踪性能变化与失败原因？ [主题详情](docs/topics/reliability.md#evaluation)

- [Spider](docs/papers.md#p02) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用训练时未见过的数据库检验多表连接和嵌套查询。 <sub>[EMNLP&nbsp;2018](https://aclanthology.org/D18-1425/) · [评测](docs/benchmarks.md#b02)</sub>
- [BIRD](docs/papers.md#p08) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在大型数据库上同时衡量查询结果是否正确、执行是否高效。 <sub>[NeurIPS&nbsp;2023](https://proceedings.neurips.cc/paper_files/paper/2023/hash/83fc8fab1710363050bbd1d4b8cc0021-Abstract-Datasets_and_Benchmarks.html) · [评测](docs/benchmarks.md#b04)</sub>
- [InfiAgent-DABench](docs/papers.md#p11) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在可执行环境中评测智能体能否分析 CSV 文件，并通过统一答案格式自动核对结果。 <sub>[ICML&nbsp;2024](https://proceedings.mlr.press/v235/hu24s.html) · [评测](docs/benchmarks.md#b05)</sub>
- [BIRD-INTERACT](docs/papers.md#p14) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在带知识库和模拟用户的数据库环境中，评测智能体的主动探索、需求澄清及查询与增删改操作。 <sub>[ICLR&nbsp;2026](https://proceedings.iclr.cc/paper_files/paper/2026/hash/496b549556509bbb9770bf9d335c5800-Abstract-Conference.html) · [评测](docs/benchmarks.md#b07)</sub>
- [GBV-SQL](docs/papers.md#p35) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 把生成的 SQL 译回自然语言，检查是否偏离原意。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.837/)</sub>
- [ROSE](docs/papers.md#p37) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 先依据用户意图判断 SQL 是否正确，再用参考查询反驳或复核判断，识别歧义与参考答案错误。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.257/)</sub>
- [Text-to-SQL Survey](docs/papers.md#p47) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从提示设计和模型微调两条路线梳理自然语言查询方法。 <sub>[ACM Computing Surveys&nbsp;2025](https://doi.org/10.1145/3737873)</sub>
- [Reasoning and Efficiency in Text-to-SQL](docs/papers.md#p48) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按推理能力与资源效率两类研究目标梳理 Text-to-SQL，并比较不同训练、搜索和验证条件下的结果。 <sub>[Electronics&nbsp;2026](https://www.mdpi.com/2079-9292/15/21/5003)</sub>
- [Holmes-SQL](docs/papers.md#p49) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过多轮 SQL 查证虚构案件，评估证据收集与推理。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.1267/)</sub>
- [FDABench2](docs/papers.md#p58) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以连续分析任务评测智能体能否复用分析步骤、学习数据空间知识，并适应数据或业务口径变化。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.16865) · [评测](docs/benchmarks.md#b13)</sub>
- [FINCH 2.0](docs/papers.md#p60) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在多轮金融问答中判断何时写 SQL、追问或拒答。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.14463) · [评测](docs/benchmarks.md#b14)</sub>
- [GEX](docs/papers.md#p61) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 提出 GEX 指标，通过检查检索证据及重映射后的执行结果，识别依赖隐藏库表或旧标识符的正确查询。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.11688)</sub>
- [SQL Tool Ablation](docs/papers.md#p63) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用只读替代工具保留字段信息但移除 SQL 翻译功能，分离工具的执行贡献和信息获取贡献。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.41327)</sub>
- [Rethinking Decomposition](docs/papers.md#p64) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在控制输入和验证流程的试点实验中，比较直接生成与任务分解，未观察到分解带来的显著准确率提升。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2611.38183)</sub>
- [CAREFUL](docs/papers.md#p69) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 检验查询是否同时满足权限、并发、业务规则和资源限制。 <sub>[NeurIPS&nbsp;2026](https://neurips.cc/virtual/2026/poster/139633) · [评测](docs/benchmarks.md#b15)</sub>
- [SWE-SQL](docs/papers.md#p71) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 构建 BIRD-CRITIC 重现真实 SQL 故障并用测试用例评测修复，同时构造训练环境培养 SQL 调试智能体。 <sub>[NeurIPS&nbsp;2025](https://proceedings.neurips.cc/paper_files/paper/2025/hash/8bfbf4ec87e1e331f0b1adc483b53b6b-Abstract-Conference.html) · [BIRD-CRITIC](docs/benchmarks.md#b22)</sub>
- [PARROT](docs/papers.md#p72) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 检查 SQL 跨方言迁移后能否执行并保持结果一致。 <sub>[arXiv&nbsp;2025](https://arxiv.org/abs/2509.23338) · [评测](docs/benchmarks.md#b23)</sub>
- [UniDataBench](docs/papers.md#p78) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 用跨来源合成数据检验分析智能体能否复现真实行业报告中的趋势，并提出能够发现关联、拆解任务和修正代码的 ReActInsight。 <sub>[ACL&nbsp;2026](https://aclanthology.org/2026.acl-long.1556/) · [评测](docs/benchmarks.md#b21)</sub>
- [DataSpace](docs/papers.md#p79) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从数据库、文档、文件和视频中取证，提交完整的 CSV 结果表。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2608.03451) · [代码](docs/projects.md#o31) · [评测](docs/benchmarks.md#b19)</sub>
- [Argo-Bench](docs/papers.md#p80) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 模拟企业外卖平台及数据仓库，以隐藏真实状态和模拟决策后果评测智能体的预测、分析及预算分配能力。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2610.02122) · [评测](docs/benchmarks.md#b18)</sub>
- [ABISS](docs/papers.md#p82) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 通过动态模拟用户评测智能体能否识别歧义或不可回答的问题，选择追问、生成 SQL 或说明无法作答。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2607.23340) · [评测](docs/benchmarks.md#b16)</sub>
- [DA-Code](docs/papers.md#p85) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在可执行项目环境中检查数据整理、图表和机器学习结果。 <sub>[EMNLP&nbsp;2024](https://aclanthology.org/2024.emnlp-main.748/) · [评测](docs/benchmarks.md#b24)</sub>
- [DSAgentBench](docs/papers.md#p86) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 让智能体操作桌面软件完成取数、建模和可视化。 <sub>[EMNLP&nbsp;2026](https://aclanthology.org/2026.emnlp-main.107/) · [评测](docs/benchmarks.md#b26)</sub>
- [Cortex Analyst Evaluations](docs/reports.md#i09) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 评测前移除待测试的示例，修改语义视图后复测同一批问题。 <sub>[Snowflake](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations)</sub>
- [OpenAI Data Agent](docs/reports.md#i11) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 追溯建表代码，区分字段相似、统计范围不同的数据表。 <sub>[OpenAI](https://openai.com/index/inside-our-in-house-data-agent/)</sub>
- [Claude Tag](docs/reports.md#i12) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在 Slack 中复用团队分析方法，结合故障记录解释指标波动。 <sub>[Anthropic](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)</sub>
- [Vera](docs/reports.md#i15) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 由业务负责人审核测试题，检查智能体能否选对表和指标定义。 <sub>[DoorDash&nbsp;2026-09-16](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)</sub>
- [Agentic Analytics Benchmark](docs/reports.md#i16) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 在合成数仓中比较查询质量、交互轮数、延迟和费用。 <sub>[ClickHouse](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist)</sub>
- [BigQuery & Looker](docs/reports.md#i18) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 分开监测运行性能和审计对话，按预计扫描量限制查询。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker)</sub>
- [Data Agent Simulation](docs/reports.md#i19) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 模拟口径冲突与重复数据，检查测试题能否识别常见错误。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents)</sub>
- [Google Data Cloud](docs/reports.md#i20) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 用目录关联指标公式、底表和连接路径，在不同环境部署智能体。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud)</sub>
- [Open Source Analytics Agents](docs/reports.md#i23) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 从一个高频问题起步，用参考 SQL 验证业务规则的改动。 <sub>[nao](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/)</sub>
- [QueryGPT](docs/reports.md#i24) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 按业务意图缩小搜索范围，请用户确认候选表后生成 SQL。 <sub>[Uber](https://www.uber.com/us/en/blog/query-gpt/)</sub>
- [Warehouse Data Access](docs/reports.md#i25) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 根据访问目的和数据所有方的规则决定是否允许预览。 <sub>[Meta](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/)</sub>
- [BIRD-INTERACT](docs/projects.md#o14) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 提供对话和自主探索两种模式，可在关联任务间保留数据库改动。 <sub>[GitHub](https://github.com/bird-bench/BIRD-Interact)</sub>
- [nao](docs/projects.md#o20) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 联查数仓与本地文件，生成可分享的交互式报表。 <sub>[GitHub](https://github.com/getnao/nao)</sub>
- [DataAgentBench](docs/projects.md#o30) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用只读查询和 Python 处理跨库问题，按各题规则校验答案。 <sub>[GitHub](https://github.com/ucbepic/DataAgentBench)</sub>
- [DataSpace](docs/projects.md#o31) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 按类型、单位和精度对齐 CSV 列，再核对各行内容及重复次数。 <sub>[GitHub](https://github.com/HKUSTDial/DataSpace)</sub>
- [Data Agent MNIST](docs/projects.md#o32) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 在自有数仓快照上比较智能体回答，用多个模型交叉评分。 <sub>[GitHub](https://github.com/ClickHouse/data-agent-mnist)</sub>
- [BIRD-INTERACT](docs/benchmarks.md#b07) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 让智能体向模拟用户澄清需求，再用测试用例核验查询结果和数据库操作。 <sub>[原文](https://bird-interact.github.io/)</sub>
- [Data Agent Benchmark (DAB)](docs/benchmarks.md#b08) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 测试智能体能否跨库对齐关联键、提取文本信息并按业务规则计算答案。 <sub>[GitHub](https://github.com/ucbepic/DataAgentBench)</sub>
- [FINCH 2.0](docs/benchmarks.md#b14) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 用金融对话及其对抗变体测试模型何时应查询、追问或拒答。 <sub>[原文](https://arxiv.org/abs/2612.14463)</sub>
- [CAREFUL](docs/benchmarks.md#b15) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在并发更新和权限约束下核对智能体的操作及数据库最终状态。 <sub>[GitHub](https://github.com/haonanw98/careful-bench)</sub>
- [DataSpace](docs/benchmarks.md#b19) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 要求智能体整合数据库与多种文件，逐行核对结果表及重复次数。 <sub>[原文](https://huggingface.co/datasets/HKUSTDial/DataSpace)</sub>
- [Awesome Text2SQL](docs/resources.md#w16) — 按模型路线查找自然语言转 SQL 的教程和论文。 <sub>[GitHub](https://github.com/eosphoros-ai/Awesome-Text2SQL)</sub>

[查看全部相关资料](docs/topics/reliability.md) · [↑ 返回目录](#top)

<a id="preparation"></a>

## 数据准备

- [DocETL](docs/papers.md#p43) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 自动重写复杂文档处理流程，并用样本文档和任务专用检查标准选择更准确的拆分、分块及汇总方案。 <sub>[PVLDB&nbsp;2025](https://doi.org/10.14778/3746405.3746426) · [代码](docs/projects.md#o13)</sub>
- [AutoPrep](docs/papers.md#p44) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 根据目标问题派生字段、统一格式，生成可直接分析的表。 <sub>[PVLDB&nbsp;2025](https://www.vldb.org/pvldb/vol18/p3504-fan.pdf)</sub>
- [DataLab](docs/papers.md#p51) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以可编辑计算笔记本统一数据准备、查询和制图，通过企业知识与智能体间的信息共享贯通 BI 工作流。 <sub>[ICDE&nbsp;2025](https://doi.org/10.1109/ICDE65448.2025.00326)</sub>
- [DA-Code](docs/papers.md#p85) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 在可执行项目环境中检查数据整理、图表和机器学习结果。 <sub>[EMNLP&nbsp;2024](https://aclanthology.org/2024.emnlp-main.748/) · [评测](docs/benchmarks.md#b24)</sub>
- [Data Agent Kit](docs/reports.md#i17) <img src="assets/icons/graph-bar-horizontal.svg" width="14" height="14" align="absmiddle" alt="报告" title="报告"> — 将支付欺诈分析从一次性笔记本转成每日运行的复核流程。 <sub>[Google Cloud](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit)</sub>
- [DocETL](docs/projects.md#o13) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 用提示词和输出字段定义文档处理流程，按质量与成本比较不同方案。 <sub>[GitHub](https://github.com/ucbepic/docetl)</sub>
- [DeepAnalyze](docs/projects.md#o22) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 对多个 CSV 和 Excel 文件执行数据准备、建模和可视化。 <sub>[GitHub](https://github.com/ruc-datalab/DeepAnalyze)</sub>
- [Data Agent Kit](docs/projects.md#o33) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 生成 dbt 转换、BigQuery 查询和可逐步检查的建模笔记本。 <sub>[GitHub](https://github.com/GoogleCloudPlatform/data-agent-kit-plugin)</sub>
- [DA-Code](docs/benchmarks.md#b24) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 在沙箱中测试数据整理、探索分析与建模，分别检查表格、图表和预测结果。 <sub>[GitHub](https://github.com/yiyihum/da-code)</sub>
- [DSAgentBench](docs/benchmarks.md#b26) <img src="assets/icons/check-circle.svg" width="14" height="14" align="absmiddle" alt="评测" title="评测"> — 让智能体操作 Ubuntu 桌面完成数据科学任务，按文件、数值或模型表现评分。 <sub>[GitHub](https://github.com/vis-nlp/DSAgentBench)</sub>

[查看全部相关资料](docs/topics/preparation.md) · [↑ 返回目录](#top)

<a id="management"></a>

## 数据管理

- [D-Bot](docs/papers.md#p57) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从数据库诊断文档提取知识，检索相关工具，并通过树搜索和智能体协作定位告警根因、生成处理建议。 <sub>[PVLDB&nbsp;2024](https://doi.org/10.14778/3675034.3675043)</sub>
- [ByteDance Data Agent](docs/papers.md#p59) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以证据、计划、结果三类契约约束大数据诊断与分析，并用 Pacta 领域语言和确定性编译器生成受业务语义约束的 SQL。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2612.10222)</sub>
- [MCP Toolbox for Databases](docs/projects.md#o25) <img src="assets/icons/code.svg" width="14" height="14" align="absmiddle" alt="项目" title="项目"> — 把数据库连接和参数化查询封装成可复用的工具。 <sub>[GitHub](https://github.com/googleapis/mcp-toolbox)</sub>

[查看全部相关资料](docs/topics/management.md) · [↑ 返回目录](#top)

<a id="guides"></a>

## 综述与教程

- [Text-to-SQL Survey](docs/papers.md#p47) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从提示设计和模型微调两条路线梳理自然语言查询方法。 <sub>[ACM Computing Surveys&nbsp;2025](https://doi.org/10.1145/3737873)</sub>
- [Reasoning and Efficiency in Text-to-SQL](docs/papers.md#p48) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 按推理能力与资源效率两类研究目标梳理 Text-to-SQL，并比较不同训练、搜索和验证条件下的结果。 <sub>[Electronics&nbsp;2026](https://www.mdpi.com/2079-9292/15/21/5003)</sub>
- [A Survey of Data Agents](docs/papers.md#p83) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 从人和智能体各自承担的决策与执行责任，理解六级自主性。 <sub>[arXiv&nbsp;2026](https://arxiv.org/abs/2510.23587)</sub>
- [Data Agents: Levels, State of the Art, and Open Problems](docs/papers.md#p84) <img src="assets/icons/book.svg" width="14" height="14" align="absmiddle" alt="论文" title="论文"> — 以 L0–L5 自主等级梳理数据管理、准备和分析系统，解释从固定流程执行到自主编排的关键变化。 <sub>[SIGMOD&nbsp;2026](https://arxiv.org/abs/2602.04261)</sub>

### 其他学习资料

- [Awesome Data Agent Papers](docs/resources.md#w06) — 按研究方向查找数据智能体论文及配套代码。 <sub>[GitHub](https://github.com/SJTU-DMTai/Awesome-Data-Agent-Papers)</sub>
- [Analytics Agent Articles](docs/resources.md#w09) — 按团队和工程问题查找企业分析智能体的实践文章。 <sub>[GitHub](https://github.com/GetCassis/analytics-agent-articles)</sub>
- [Awesome Finance Agents](docs/resources.md#w12) — 按金融业务查找智能体项目、数据工具与评测基准。 <sub>[GitHub](https://github.com/aowang-ai/awesome-finance-agents)</sub>
- [Awesome AI Agents](docs/resources.md#w13) — 按类别和用途查找开源及商业智能体的功能说明、文档和仓库。 <sub>[GitHub](https://github.com/e2b-dev/awesome-ai-agents)</sub>
- [Awesome List of AI Agents](docs/resources.md#w14) — 按技术类别或 GitHub 星标增长榜查找智能体项目和代码。 <sub>[GitHub](https://github.com/slavakurilyak/awesome-ai-agents)</sub>
- [The Data Engineering Handbook](docs/resources.md#w15) — 从入门路线图和实战项目了解数据工程工具与工作流程。 <sub>[GitHub](https://github.com/DataExpert-io/data-engineer-handbook)</sub>
- [Awesome Text2SQL](docs/resources.md#w16) — 按模型路线查找自然语言转 SQL 的教程和论文。 <sub>[GitHub](https://github.com/eosphoros-ai/Awesome-Text2SQL)</sub>
- [Awesome-LLM-based-Text2SQL](docs/resources.md#w17) — 按上下文学习与微调方法检索论文、数据集和项目。 <sub>[GitHub](https://github.com/DEEP-PolyU/Awesome-LLM-based-Text2SQL)</sub>
- [Awesome Data Agents](docs/resources.md#w18) — 按自主等级与任务查找论文、系统案例和 SIGMOD 教程。 <sub>[GitHub](https://github.com/HKUSTDial/awesome-data-agents)</sub>

### 学术检索与通用资源

- [中国计算机学会推荐国际学术会议和期刊目录](docs/resources.md#w01) — 按研究领域查询计算机会议和期刊的全称、出版社及 CCF 推荐类别。 <sub>[原文](https://www.ccf.org.cn/Academic_Evaluation/By_category/)</sub>
- [ACL Anthology](docs/resources.md#w02) — 按会议、期刊和年份检索计算语言学与自然语言处理论文。 <sub>[原文](https://aclanthology.org/)</sub>
- [Proceedings of the VLDB Endowment (PVLDB)](docs/resources.md#w03) — 按卷查阅数据库研究论文，并查看投稿指南与研究复现说明。 <sub>[原文](https://www.vldb.org/pvldb/)</sub>
- [Proceedings of Machine Learning Research (PMLR)](docs/resources.md#w04) — 按机器学习会议名称和年份查找论文集及对应卷号。 <sub>[原文](https://proceedings.mlr.press/)</sub>
- [dblp: computer science bibliography](docs/resources.md#w05) — 按作者、题名或出版物检索计算机文献，核对论文的出版信息。 <sub>[原文](https://dblp.org/)</sub>
- [arXiv](docs/resources.md#w07) — 按学科浏览数据库、人工智能和多智能体系统等方向的预印本。 <sub>[原文](https://arxiv.org/)</sub>
- [ACM Digital Library](docs/resources.md#w08) — 按关键词或出版物检索计算机文献，查看摘要、引文和全文入口。 <sub>[原文](https://dl.acm.org/)</sub>
- [NeurIPS 2026 · Downloads](docs/resources.md#w10) — 按标题查找 NeurIPS 2026 的论文、研讨会等活动。 <sub>[原文](https://neurips.cc/Downloads/2026)</sub>
- [OpenReview](docs/resources.md#w11) — 按年份和专题查找会议、期刊与研讨会的投稿入口。 <sub>[原文](https://openreview.net/)</sub>

[↑ 返回目录](#top) · [English](README.md) · [参与维护](CONTRIBUTING.md)
