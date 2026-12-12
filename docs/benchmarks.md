# 数据集与评测 · 4

[首页](../README.md) · [系统案例](systems.md)

<a id="b06"></a>

**[Spider 2.0](https://spider2-sql.github.io/)**

Spider 2.0 把企业查数问题放进包含真实数据库、项目代码和文档的工作环境。智能体需要找到相关字段、辨认 SQL 方言，并通过一次或多次查询交付结果。不同赛道使用的数据库和工具环境不同。

[原文](https://spider2-sql.github.io/) · B06

学术论文 [Spider 2.0: Evaluating Language Models on Real-World Enterprise Text-to-SQL Workflows](papers.md#p13)

[查询生成与结构化推理](topics/query-generation.md) · [自主执行与数据分析](topics/agentic-analytics.md) · 核读 2026-12-12 · 官方原文

---

<a id="b07"></a>

**[BIRD-INTERACT](https://bird-interact.github.io/)**

BIRD-INTERACT 为智能体提供数据库文档、知识库和模拟用户。对话模式按规定阶段澄清需求和处理追问，智能体模式允许自主选择提问、查看文档或执行 SQL。评测通过测试用例检查查询结果和数据库操作。

[原文](https://bird-interact.github.io/) · B07

学术论文 [BIRD-INTERACT: Re-imagining Text-to-SQL Evaluation via Lens of Dynamic Interactions](papers.md#p14)

[自主执行与数据分析](topics/agentic-analytics.md) · [可信性与评测](topics/reliability.md) · 核读 2026-12-12 · 官方原文

---

<a id="b09"></a>

**[BIRD-Ent](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)**

BIRD-Ent 从 BIRD 扩展出包含大量候选表的数据库环境，把解题所需的外部知识拆入文档。系统需要同时找到相关表和业务规则，再生成 SQL。

[原文](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent) · B09

学术论文 [Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge](papers.md#p24)

[数据理解与知识对齐](topics/understanding.md) · [查询生成与结构化推理](topics/query-generation.md) · 核读 2026-12-13 · README

---

<a id="b10"></a>

**[Spider-Ent](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent)**

Spider-Ent 从 Spider 构建更大的候选表集合，引入分层命名、缩写和冗余表列，考查模型在相似结构中定位字段并生成 SQL 的能力。

[原文](https://huggingface.co/datasets/jjjycaptain/BIRD-Spider-Ent) · B10

学术论文 [Text-to-SQL Benchmarks Toward Enterprise Realities: Under Massive Scopes, Complex Schemas and Scattered Knowledge](papers.md#p24)

[数据理解与知识对齐](topics/understanding.md) · [查询生成与结构化推理](topics/query-generation.md) · 核读 2026-12-13 · README

---
