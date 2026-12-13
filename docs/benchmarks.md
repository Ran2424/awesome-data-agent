<a id="top"></a>

# 数据集与评测 · Benchmarks

[首页](../README.md) · [系统案例](systems.md) · 共 26 条

[WikiSQL](#b01) · [Spider](#b02) · [CoSQL](#b03) · [BIRD](#b04) · [InfiAgent-DABench](#b05) · [Spider 2.0](#b06) · [BIRD-INTERACT](#b07) · [Data Agent Benchmark (DAB)](#b08) · [BIRD-Ent](#b09) · [Spider-Ent](#b10) · [VLD-Bench](#b11) · [EntSQL](#b12) · [FDABench2](#b13) · [FINCH 2.0](#b14) · [CAREFUL](#b15) · [ABISS](#b16) · [TERN](#b17) · [Argo-Bench](#b18) · [DataSpace](#b19) · [DevRev NL2SQL](#b20) · [UniDataBench](#b21) · [BIRD-CRITIC](#b22) · [PARROT](#b23) · [DA-Code](#b24) · [DABstep](#b25) · [DSAgentBench](#b26)

<a id="b01"></a>

**[WikiSQL](https://github.com/salesforce/WikiSQL)**

评测 · [提出论文 · arXiv 2017](papers.md#p01)

WikiSQL 测试模型能否把自然语言问题转成单表 SQL。按榜单规则，模型推理时只接收问题和表结构，不能直接读取表中数据。模型逐题提交目标列、聚合操作和筛选条件。执行准确率统计查询结果与参考答案一致的比例，逻辑形式准确率统计查询与参考查询完全匹配的比例。不同查询可能在同一张表上碰巧得到相同结果。

[![](../assets/icons/github.svg) 评测来源](https://github.com/salesforce/WikiSQL) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b02"></a>

**[Spider](https://github.com/taoyds/spider)**

评测 · [提出论文 · EMNLP 2018](papers.md#p02)

Spider 要求模型根据单轮自然语言问题和指定数据库的表结构生成 SQL，可从 SQLite 库中查找条件值。按数据库划分时，测试库在训练中未出现，考查跨库生成多表连接、嵌套查询等复杂 SQL 的能力。原论文逐子句比较组成项集合，全部匹配才算整条正确，忽略值字符串。官方于 2020 年宣布改用测试套件准确率。

[![Spider · 核心图](../assets/papers/P02_fig2.png)](https://aclanthology.org/D18-1425.pdf#page=3)

[![](../assets/icons/github.svg) 评测来源](https://github.com/taoyds/spider) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b03"></a>

**[CoSQL](https://yale-lily.github.io/cosql)**

评测 · [提出论文 · EMNLP-IJCNLP 2019](papers.md#p03)

CoSQL 用训练时未见的数据库测试多轮查询。模型根据库表结构和对话历史，逐轮为可查询的问题生成 SQL。遇到歧义时，输入可包含用户已确认的澄清内容。榜单按单问和整段对话分别统计忽略常量值的 SQL 结构匹配率和带值执行匹配率。另两项任务按 BLEU、逻辑正确率和语法评分评价查询结果解说，按准确率评价用户对话行为分类。

[![CoSQL · 核心图](../assets/papers/P03_fig1.png)](https://aclanthology.org/D19-1204.pdf#page=1)

[![](../assets/icons/file.svg) 评测来源](https://yale-lily.github.io/cosql) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="b04"></a>

**[BIRD](https://bird-bench.github.io/)**

评测 · [提出论文 · NeurIPS 2023](papers.md#p08)

BIRD 要求模型根据单轮自然语言问题和数据库结构生成可执行的 SQL。模型需处理格式不统一的字段值，原论文分别测试提供和不提供外部知识提示的情形。执行准确率（EX）统计预测查询与参考查询在给定数据库上结果集相同的题目比例。原版 VES 仅对结果正确的查询按相对耗时计分，官网后续测试改用 R-VES。

[![BIRD · 核心图](../assets/papers/P08_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2023/file/83fc8fab1710363050bbd1d4b8cc0021-Paper-Datasets_and_Benchmarks.pdf#page=3)

[![](../assets/icons/file.svg) 评测来源](https://bird-bench.github.io/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="b05"></a>

**[InfiAgent-DABench](https://github.com/InfiAgent/InfiAgent)**

评测 · [提出论文 · ICML 2024](papers.md#p11)

智能体根据 CSV 文件、问题和计算约束，在 Python 沙箱中运行代码，可根据报错修改代码，最后提交统计量或模型预测准确率等答案。论文中的评测流程用 GPT-3.5 统一答案格式，再用正则表达式提取各项结果，与标准答案逐项精确匹配。全部子题答对才算整题正确，准确率按整题计算。该基准只评有确定答案的问题，不评图表质量。

[![InfiAgent-DABench · 核心图](../assets/papers/P11_fig1.png)](https://raw.githubusercontent.com/mlresearch/v235/main/assets/hu24s/hu24s.pdf#page=2)

[![](../assets/icons/github.svg) 评测来源](https://github.com/InfiAgent/InfiAgent) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="b06"></a>

**[Spider 2.0](https://spider2-sql.github.io/)**

评测 · [提出论文 · ICLR 2025](papers.md#p13)

Spider 2.0 把企业查数问题放进包含真实数据库、项目代码和文档的工作环境。智能体需要找到相关字段、辨认 SQL 方言，并通过一次或多次查询交付结果。不同赛道使用的数据库和工具环境不同。

[![](../assets/icons/file.svg) 评测来源](https://spider2-sql.github.io/) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="b07"></a>

**[BIRD-INTERACT](https://bird-interact.github.io/)**

评测 · [提出论文 · ICLR 2026](papers.md#p14)

BIRD-INTERACT 为智能体提供数据库文档、知识库和模拟用户。对话模式按规定阶段澄清需求和处理追问，智能体模式允许自主选择提问、查看文档或执行 SQL。评测通过测试用例检查查询结果和数据库操作。

[![](../assets/icons/file.svg) 评测来源](https://bird-interact.github.io/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="b08"></a>

**[Data Agent Benchmark (DAB)](https://github.com/ucbepic/DataAgentBench)**

评测 · [提出论文 · EMNLP 2026](papers.md#p15)

智能体根据自然语言问题和库表说明，可反复只读查询多个数据库并运行 Python，对齐格式不一致的关联键，从文本中提取信息，按业务规则计算并提交答案。逐题脚本检查数值是否在容差内、集合元素是否齐全。Pass@1 先在各数据集内平均每题通过率，再对各数据集等权平均。仅覆盖答案确定的只读分析。

[![Data Agent Benchmark (DAB) · 核心图](../assets/papers/P15_fig1.png)](https://aclanthology.org/2026.emnlp-main.1872.pdf#page=2)

[![](../assets/icons/github.svg) 评测来源](https://github.com/ucbepic/DataAgentBench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="b09"></a>

**[BIRD-Ent](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)**

评测 · [提出论文 · Findings of EMNLP 2026](papers.md#p24)

BIRD-Ent 从 BIRD 扩展出包含大量候选表的数据库环境，把解题所需的外部知识拆入文档。系统需要同时找到相关表和业务规则，再生成 SQL。

[![](../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b10"></a>

**[Spider-Ent](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)**

评测 · [提出论文 · Findings of EMNLP 2026](papers.md#p24)

Spider-Ent 从 Spider 构建更大的候选表集合，引入分层命名、缩写和冗余表列，考查模型在相似结构中定位字段并生成 SQL 的能力。

[![](../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b11"></a>

**[VLD-Bench](https://github.com/athenarc/experimental-analysis-of-value-linking)**

评测 · [提出论文 · PACMMOD (SIGMOD) 2026](papers.md#p19)

VLD-Bench 在 BIRD 和 Spider 的问句中引入拼写错误、改述等 18 类取值差异，共生成 2,020 题。系统可检索数据库索引，返回候选值。评测统计候选值的精确率，每题找齐参考 SQL 所需的全部值才算完全召回。端到端测试按生成 SQL 与参考 SQL 执行结果一致的比例计分，适合比较同一系统在改写前后的表现。

[![](../assets/icons/github.svg) 评测来源](https://github.com/athenarc/experimental-analysis-of-value-linking) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b12"></a>

**[EntSQL](https://huggingface.co/datasets/XuWave/Rethinking_Enterprise_Text_to_SQL)**

评测 · [提出论文 · arXiv 2026](papers.md#p23)

EntSQL 覆盖五个企业业务领域。模型根据中文或英文问题、数据库结构和企业长文档，找出适用的业务规则，生成 SQL，在提供的 SQLite 库上执行并提交 CSV 结果。论文按每题一条最终查询计算执行准确率，结果经规范化后与参考查询结果一致即判对，未指定排序时忽略行序。公开数据集未附标准答案，本地脚本可检查提交格式。

[![EntSQL · 核心图](../assets/papers/P23_fig1.png)](https://arxiv.org/pdf/2606.03363#page=3)

[![](../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/XuWave/Rethinking_Enterprise_Text_to_SQL) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b13"></a>

**[FDABench2](https://github.com/fdabench/FDABench2)**

评测 · [提出论文 · arXiv 2026](papers.md#p58)

智能体在同一数据空间内依次处理分析请求，可查阅只读数据库、文件和文档，并按实验设置沿用前题日志、笔记或程序。评测考查能否复用分析步骤、迁移业务知识，以及规则变更后能否区分新旧规则的适用范围。每题按指定字段提交 JSON，数值按容差核对，列表等按指定规则比对，全部确定性检查通过才算答对，过程评分项不计入准确率。Lite 中有 142 题由维护者判分。

[![FDABench2 · 核心图](../assets/papers/P58_fig2.png)](https://arxiv.org/pdf/2612.16865#page=4)

[![](../assets/icons/github.svg) 评测来源](https://github.com/fdabench/FDABench2) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="b14"></a>

**[FINCH 2.0](https://arxiv.org/abs/2612.14463)**

评测 · [提出论文 · arXiv 2026](papers.md#p60)

评测在合成金融数据库上逐轮回放英文对话。模型根据完整库表结构、当前问题和同一话题下的用户前文，提交 SQLite 查询、提出澄清问题或解释拒答原因。追问不会改变后续对话。原题及其所有对抗变体均须选对动作，可回答时查询结果与参考结果按单元格计算的 F₂ 还须达到 0.80，才算该轮通过。整段对话须每轮都通过。

[![FINCH 2.0 · 核心图](../assets/papers/P60_fig1.png)](https://arxiv.org/pdf/2612.14463#page=2)

[![](../assets/icons/file.svg) 评测来源](https://arxiv.org/abs/2612.14463) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b15"></a>

**[CAREFUL](https://github.com/haonanw98/careful-bench)**

评测 · [提出论文 · NeurIPS 2026](papers.md#p69)

智能体接收自然语言请求，可在操作预算内查阅表结构和规则、执行只读 SQL、向模拟用户追问，最后提交查询、写入数据或拒绝违规请求。评测覆盖并发更新、访问控制、数据完整性与执行效率，逐项核对操作、数据库终态、耗时和后续问答。每个请求的必检项全部合格才算任务通过，另按权重计算部分得分。并发事件按预设时点触发。

[![](../assets/icons/github.svg) 评测来源](https://github.com/haonanw98/careful-bench) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b16"></a>

**[ABISS](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction)**

评测 · [提出论文 · arXiv 2026](papers.md#p82)

ABISS 用基于 BIRD 和 Spider 构造的自然语言问题，测试文本转 SQL 系统能否区分可回答、有歧义和无法回答的问题。系统最多可向模拟用户追问三次。可回答题和歧义题按最终 SQL 的执行结果与用户意图对应的参考结果是否等价计分，允许多返回列。无法回答时须解释原因，由掌握隐藏信息的评审模型多数表决。

[![ABISS · 核心图](../assets/papers/P82_fig2.png)](https://arxiv.org/pdf/2607.23340#page=5)

[![](../assets/icons/github.svg) 评测来源](https://github.com/giosullutrone/ABISS-Evaluating-Text-to-SQL-Systems-Through-Agent-Interaction) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b17"></a>

**[TERN](https://github.com/chris265100/TSSDA)**

评测 · [提出论文 · arXiv 2026](papers.md#p81)

TERN 收录来自 32 个工业时序数据库的 13,182 组自然语言问题与参考查询。模型根据问题和数据库模式，按目标方言的语法及可用时序算子生成查询。基础、标准和分析三个子集分别考查简单查询、中等难度查询和多步时序运算。执行成功率（SER）统计能运行的预测占比，执行准确率（EX）要求结果与参考查询一致。

[![](../assets/icons/github.svg) 评测来源](https://github.com/chris265100/TSSDA) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b18"></a>

**[Argo-Bench](https://github.com/TextQLLabs/Argo-Bench)**

评测 · [提出论文 · arXiv 2026](papers.md#p80)

Argo-Bench v1.5 围绕模拟纽约外卖平台设置了 209 道运营题。智能体按题目限定的时间范围用只读 SQL 探查数据仓库，在 Python 中分析并提交封禁名单、预测值或看板数据源。远程服务按对应版本的隐藏答案给提交记录打分，文字回答不计分。无密钥时，本地只能统计正式任务的提交率。重建仓库后，分数与 v1.1 不可直接比较。

[![Argo-Bench · 核心图](../assets/papers/P80_fig1.png)](https://arxiv.org/pdf/2610.02122#page=2)

[![](../assets/icons/github.svg) 评测来源](https://github.com/TextQLLabs/Argo-Bench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="b19"></a>

**[DataSpace](https://huggingface.co/datasets/HKUSTDial/DataSpace)**

评测 · [提出论文 · arXiv 2026](papers.md#p79)

智能体收到自然语言问题和独立工作目录，可用 SQL、代码及文档和视频解析工具整合多源证据，提交完整的 CSV 结果表。评测器忽略列名和列序，按类型和精度规范化数值，逐行核对内容及重复次数，仅在题目要求排序时检查行序。整表匹配才算答对，未提交的题目计为错误。官方统计全部 410 题的正确率，公开答案仅供本地核验其中 60 题。

[![DataSpace · 核心图](../assets/papers/P79_fig2.png)](https://arxiv.org/pdf/2608.03451#page=4)

[![](../assets/icons/file.svg) 评测来源](https://huggingface.co/datasets/HKUSTDial/DataSpace) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="b20"></a>

**[DevRev NL2SQL](https://arxiv.org/abs/2609.04641)**

评测 · [提出论文 · arXiv 2026](papers.md#p75)

DevRev NL2SQL 用 900 道自然语言问题测试嵌套查询生成，涉及 Snowflake 中 15 类实体的数组展开和多跳关联。论文中的系统可查表结构、根据执行反馈修订 SQL。只有通过静态检查与改写、在实际数据库执行成功，且 GPT-5.2 根据问题、SQL、表结构和前五行结果判定答案正确，才算正确。论文附录列出发布计划，未提供数据下载地址。

[![](../assets/icons/file.svg) 评测来源](https://arxiv.org/abs/2609.04641) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b21"></a>

**[UniDataBench](https://aclanthology.org/2026.acl-long.1556/)**

评测 · [提出论文 · ACL 2026](papers.md#p78)

智能体用代码读取基于行业报告合成的 CSV、SQLite、NoSQL 或文本资料，围绕业务问题提取分析结论。各方法提交相同数量的结论。评测器为每条参考结论选出 G-Eval 相似度最高的生成结论，取这些分数的均值，另将生成结论的摘要与参考摘要对照，评估连贯性和正确性。基准考查能否找回预设规律，不衡量开放式探索能力。

[![UniDataBench · 核心图](../assets/papers/P78_fig3.png)](https://aclanthology.org/2026.acl-long.1556.pdf#page=6)

[![](../assets/icons/file.svg) 评测来源](https://aclanthology.org/2026.acl-long.1556/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="b22"></a>

**[BIRD-CRITIC](https://github.com/bird-bench/BIRD-CRITIC-1)**

评测 · [提出论文 · NeurIPS 2025](papers.md#p71)

模型根据用户的问题描述、数据库结构和有缺陷的 SQL，提交修复后的 SQL。论文比较了直接作答和调用工具或执行 SQL、根据反馈调试的方式。评测脚本按题检查查询结果、数据库状态变化或用户指定的写法，优化题还会检查执行计划。成功率按通过该题全部测试的任务占比计算。公开数据不含参考解和测试用例，复评需另行申请。

[![BIRD-CRITIC · 核心图](../assets/papers/P71_fig2.png)](https://proceedings.neurips.cc/paper_files/paper/2025/file/8bfbf4ec87e1e331f0b1adc483b53b6b-Paper-Conference.pdf#page=3)

[![](../assets/icons/github.svg) 评测来源](https://github.com/bird-bench/BIRD-CRITIC-1) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="b23"></a>

**[PARROT](https://github.com/OpenDataBox/PARROT)**

评测 · [提出论文 · arXiv 2025](papers.md#p72)

PARROT 主集含 598 对跨方言 SQL。系统根据源方言、目标方言和源 SQL，用规则或模型生成并提交目标 SQL，禁止针对测试集手工调优。论文分别统计译文在目标库中无兼容性错误的执行比例，以及查询结果与源库严格一致的比例。后者仅在有数据时核验，格式、精度和显示顺序都须一致。

[![PARROT · 核心图](../assets/papers/P72_fig2.png)](https://arxiv.org/pdf/2509.23338#page=4)

[![](../assets/icons/github.svg) 评测来源](https://github.com/OpenDataBox/PARROT) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

<a id="b24"></a>

**[DA-Code](https://github.com/yiyihum/da-code)**

评测 · [提出论文 · EMNLP 2024](papers.md#p85)

共 500 道数据整理、探索性分析和机器学习题。智能体按题意在 Docker 沙箱中用 Bash、Python 和 SQL 探查文件与数据库，根据执行反馈修改代码。表格须在指定列上与参考结果一致，图表须匹配数据和指定绘图属性。机器学习结果按各题指标相对基线和最佳成绩归一化到 0～1。仓库仅附 100 个样例，全量数据需另取。

[![DA-Code · 核心图](../assets/papers/P85_fig2.png)](https://aclanthology.org/2024.emnlp-main.748.pdf#page=3)

[![](../assets/icons/github.svg) 评测来源](https://github.com/yiyihum/da-code) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md)

---

<a id="b25"></a>

**[DABstep](https://huggingface.co/blog/dabstep)**

评测

DABstep 以 Adyen 的支付分析工作为原型，首版用合成数据考查欺诈率和手续费等问题。智能体可反复执行代码，结合交易表、费率规则和业务手册，按题目要求提交短文本、数值或列表。排行榜按题判对错，数值采用自适应容差，字符串归一化后按相似度阈值匹配，列表归一化后逐项比较。

[![](../assets/icons/file.svg) 评测来源](https://huggingface.co/blog/dabstep) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="b26"></a>

**[DSAgentBench](https://github.com/vis-nlp/DSAgentBench)**

评测 · [提出论文 · EMNLP 2026](papers.md#p86)

智能体接收自然语言任务，依据截图或无障碍树操作 Ubuntu 桌面，在 VS Code 或 Jupyter 中清洗数据、查询数据库或建模，按要求保存脚本、图表或模型。评测器按题检查文件、数值误差或模型性能，分项给分。部分图表和报告通过规则检查后，再由模型评审。每题满分 1 分，论文将得分达到 0.95 的任务计为成功。

[![DSAgentBench · 核心图](../assets/papers/P86_fig4.png)](https://aclanthology.org/2026.emnlp-main.107.pdf#page=6)

[![](../assets/icons/github.svg) 评测来源](https://github.com/vis-nlp/DSAgentBench) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md)

---

[↑ 返回页首](#top)
