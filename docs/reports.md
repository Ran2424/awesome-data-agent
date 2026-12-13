<a id="top"></a>

# 报告与文档 · Reports

[首页](../README.md) · [系统案例](systems.md) · 共 23 条

[Anthropic (2)](#group-i12) · [ClickHouse (1)](#group-i16) · [DataHub (1)](#group-i22) · [Databricks (1)](#group-i02) · [DoorDash (1)](#group-i15) · [Google Cloud (6)](#group-i03) · [Meta (1)](#group-i25) · [Microsoft (2)](#group-i05) · [OpenAI (2)](#group-i11) · [Oracle (1)](#group-i08) · [Palantir (1)](#group-i07) · [Snowflake (2)](#group-i01) · [Uber (1)](#group-i24) · [nao (1)](#group-i23)

<a id="group-i12"></a>

## Anthropic

<a id="i12"></a>

**[Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions)**

报告 · Anthropic

Slack 用户往往只看到一两个数字，难以察觉指标口径已变。Anthropic 让 Claude Tag 每次会话重读数据仓库项目中的技能文件，按团队约定做漏斗分析或预测，并检索同期故障记录解释指标波动。团队限制共享服务账号可读的表和列，按业务域跟踪经语义层查询的比例，借此发现过时的技能或尚未覆盖的问题。

[![Self-service data analytics in Slack: how Anthropic deploys Claude Tag for ad-hoc questions · 核心图](../assets/reports/I12.png)](https://assets.claude.com/6b2efdbb4fb54c3220f5c57ab7db76ec0e2fdf38.png)

[![](../assets/icons/file.svg) 报告原文](https://claude.com/resources/articles/self-service-data-analytics-in-slack-how-anthropic-deploys-claude-tag-for-ad-hoc-questions) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="i26"></a>

**[Building effective agents](https://www.anthropic.com/engineering/building-effective-agents)**

报告 · Anthropic

Anthropic 用“谁决定下一步”区分工作流和自主智能体。即使由模型临时拆分子任务，只要分派、执行和汇总的顺序由代码规定，仍属于工作流。当任务的步骤和轮数难以预知时，智能体可根据工具返回值或代码执行结果选择下一步，遇阻时请求人工判断，并通过迭代上限控制成本。

[![Building effective agents · 核心图](../assets/reports/I26.png)](https://assets.claude.com/ecba32d35b19d94e892c3c89c3bf59b130e25eb0.png)

[![](../assets/icons/file.svg) 报告原文](https://www.anthropic.com/engineering/building-effective-agents) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

[↑ 返回页首](#top)

<a id="group-i16"></a>

## ClickHouse

<a id="i16"></a>

**[The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist)**

报告 · ClickHouse

ClickHouse 从内部分析助手的日志中筛出 201 道业务题，把脱敏后的实体植入保留原表关系的合成数仓，让 29 个模型自行找表、多轮查询。三种模型独立求解，以多数一致的结果为参考。评审团结合结果集比对和文字答案判分，团队再按轮次、耗时和估算费用比较模型，并检查模型是否查到目标表、分析计划是否出错。

[![The Agentic Analytics Benchmark: Measuring model accuracy and efficiency in analytical agents · 核心图](../assets/reports/I16.png)](https://clickhouse.com/uploads/jury_scoring_136c3e4d58.png)

[![](../assets/icons/file.svg) 报告原文](https://clickhouse.com/blog/agentic-analytics-benchmark-data-agent-mnist) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

相关项目 [Data Agent MNIST](projects.md#o32)

---

[↑ 返回页首](#top)

<a id="group-i22"></a>

## DataHub

<a id="i22"></a>

**[Introducing DataHub Analytics Agent](https://datahub.com/blog/datahub-analytics-agent/)**

报告 · DataHub

为减少 SQL 能执行却用错收入口径或查到过期数据的情况，DataHub Analytics Agent 在生成 SQL 前通过 MCP 和 Agent Context Kit 查询企业目录，按术语表解释指标，优先选取文档齐全、负责人活跃的表，并在数据过期时提示用户。对话中遇到未定义的术语或缺失的表说明时，智能体向目录提交草案，供数据团队审核。

[![](../assets/icons/file.svg) 报告原文](https://datahub.com/blog/datahub-analytics-agent/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

相关项目 [DataHub Analytics Agent](projects.md#o21)

---

[↑ 返回页首](#top)

<a id="group-i02"></a>

## Databricks

<a id="i02"></a>

**[Curate an effective Genie Agent](https://docs.databricks.com/aws/en/genie-agents/best-practices)**

报告 · Databricks

Databricks 建议从少量表和常见业务问题入手配置 Genie Agent。用列描述和同义词帮助 Genie 选列，用知识库中的 SQL 表达式统一指标和筛选口径，再用完整查询示范复杂问法。对于销售分析缺少时间范围等情况，用文字规定何时追问。配置者检查生成的 SQL，将审核过的问题及不同问法用于回归测试。

[![](../assets/icons/file.svg) 报告原文](https://docs.databricks.com/aws/en/genie-agents/best-practices) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

[↑ 返回页首](#top)

<a id="group-i15"></a>

## DoorDash

<a id="i15"></a>

**[Inside Vera, DoorDash’s Data Agent](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)**

报告 · DoorDash · 2026-09-16

DoorDash 的数据源分散，同一指标在不同业务线可能有不同口径。Vera 并行检索业务人员编写的指标说明和已建模的表、字段与关联关系，将查询限制在已验证的数据源内。团队从日常讨论和工单中提炼评测题，由业务负责人审核，用这些题决定新知识何时可以启用，并检查系统是否选对表、答对问题。

[![Inside Vera, DoorDash’s Data Agent · 核心图](../assets/reports/I15.png)](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/)

[![](../assets/icons/file.svg) 报告原文](https://careersatdoordash.com/blog/inside-vera-doordashs-data-agent/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回页首](#top)

<a id="group-i03"></a>

## Google Cloud

<a id="i03"></a>

**[Conversational analytics overview](https://docs.cloud.google.com/bigquery/docs/conversational-analytics)**

报告 · Google Cloud

BigQuery 建议先把关联表连接成视图，减少智能体猜错连接条件的机会。配置业务上下文时，优先提供已验证查询，让匹配的问题直接执行预设 SQL，再用术语表把业务概念对应到具体列，用自然语言指令规定财务日历等通用规则。若多个团队对同一指标的定义有分歧，可拆分智能体，避免指令冲突。

[![](../assets/icons/file.svg) 报告原文](https://docs.cloud.google.com/bigquery/docs/conversational-analytics) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="i04"></a>

**[Conversational Analytics in Looker overview](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview)**

报告 · Google Cloud

Looker 对话分析让 Gemini 根据 LookML 字段定义和智能体指令，把业务用语映射到维度与度量。遇到“NY”这类可能指城市或州的取值，智能体可抽样检查字段或向用户追问。智能体选定字段、筛选条件、排序和返回条数后，Looker 按模型中的关联、聚合和权限规则生成并执行查询，再由 Gemini 解读结果。

[![](../assets/icons/file.svg) 报告原文](https://docs.cloud.google.com/looker/docs/conversational-analytics-overview) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

<a id="i17"></a>

**[Agentic data science with the Data Agent Kit](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit)**

报告 · Google Cloud

文章以支付欺诈复核为例，展示如何用 Data Agent Kit 将手动分析改为每日任务。智能体生成 PySpark 笔记本和 dbt 项目，开发者审核去重与关联逻辑，用有标签的交易训练随机森林。工具将 YAML 定义转成 Airflow DAG，每日导入、清洗数据并复用模型评分，将欺诈概率达到 50% 的无标签交易写入 Spanner 供人工复核。

[![Agentic data science with the Data Agent Kit · 核心图](../assets/reports/I17.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/5_spanner_results.max-1800x1800.png)

[![](../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/bringing-you-the-data-agent-kit) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [数据准备](topics/preparation.md)

相关项目 [Data Agent Kit](projects.md#o33)

---

<a id="i18"></a>

**[New AI agent observability and governance across BigQuery and Looker](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker)**

报告 · Google Cloud

Google Cloud 将智能体运行监测与对话审计分开。内置智能体的脱敏追踪不含提示词和生成的 SQL，按智能体启用的会话日志遇到受行列策略保护的数据源时会跳过该轮。团队可在 BigQuery 和 Looker 查看延迟与用量，按预估扫描量拦截超限查询，并将 Prism 上线前评测结果与生产日志对照。

[![New AI agent observability and governance across BigQuery and Looker · 核心图](../assets/reports/I18.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/1_-_Unified_Agent_Observability_Framework_.max-1600x1600.png)

[![](../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/enterprise-ai-agent-observability-with-bigquery-and-looker) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="i19"></a>

**[Frontier and Center: Why your data agents need a “wind tunnel”](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents)**

报告 · Google Cloud

Google Cloud 用内部模拟器测试数据智能体能否识别相互矛盾的指标口径。语言模型先把业务规则和员工误解写入蓝图，模拟器再按固定种子重放业务事件，生成数据表并记录注入的重复行等异常。出题程序据此计算参考答案，另跑易错 SQL，确认误用口径或漏掉去重会改变结果。智能体只能通过只读工具查表和检索文档。

[![Frontier and Center: Why your data agents need a “wind tunnel” · 核心图](../assets/reports/I19.png)](https://storage.googleapis.com/gweb-cloudblog-publish/images/2_pMgxVcc.max-900x900.png)

[![](../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/a-data-simulator-to-test-agents) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="i20"></a>

**[What’s new with Google Data Cloud](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud)**

报告 · Google Cloud

Google Cloud 按周汇总数据产品更新。围绕对话式分析，Knowledge Catalog 把不同平台的指标公式、关联路径和底表组织成上下文图，供智能体查询时复用。团队可将已发布的 BigQuery 智能体配置导出到 Git，用 Cloud Build 跨环境部署。汇总还介绍了用合成数据和参考答案测试智能体、按语义评估 SQL 的方法。

[![](../assets/icons/file.svg) 报告原文](https://cloud.google.com/blog/products/data-analytics/whats-new-with-google-data-cloud) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

[↑ 返回页首](#top)

<a id="group-i25"></a>

## Meta

<a id="i25"></a>

**[Creating AI agent solutions for warehouse data access and security](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/)**

报告 · Meta

跨团队探索数据时，用户往往只需查看少量记录，按团队角色审批却难以判断这次访问的用途。Meta 让使用方智能体结合近期活动、个人资料和查询形式推断任务，所有方智能体据此查阅表列说明与操作规程，给出预览决定及理由。系统按每日访问额度和风险规则约束预览，并用历史请求做每日回归评测。

[![Creating AI agent solutions for warehouse data access and security · 核心图](../assets/reports/I25.png)](https://engineering.fb.com/wp-content/uploads/2025/07/image12.png)

[![](../assets/icons/file.svg) 报告原文](https://engineering.fb.com/2025/08/13/data-infrastructure/agentic-solution-for-warehouse-data-access/) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

[↑ 返回页首](#top)

<a id="group-i05"></a>

## Microsoft

<a id="i05"></a>

**[Add and configure data sources in Fabric data agent](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources)**

报告 · Microsoft

Microsoft Fabric Data Agent 最多可组合五个数据源。指南按六类来源说明如何选源、限定查询范围和配置示例。SQL 服务按向量相似度检索问句与 SQL 示例，辅助生成 T-SQL。Power BI 语义模型的预览配置则允许在问题匹配时直接运行预写的 DAX。使用本体时，智能体依据实体绑定定位底层来源，由该来源按提问者权限执行查询。

[![](../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/en-us/fabric/data-science/data-agent-add-datasources) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="i06"></a>

**[Use Ontology as context in Fabric data agent](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources)**

报告 · Microsoft

用户按业务术语提问时，Fabric 数据智能体通过只读本体中的实体、同义词和绑定关系定位底层数据源，生成 SQL、KQL 或 DAX，由数据源按提问者权限执行。若查询选错表，可将运行步骤中的查询与下载的本体上下文对照，检查实体映射。共享定义需在本体中修改，刷新后再测试。

[![Use Ontology as context in Fabric data agent · 核心图](../assets/reports/I06.png)](https://learn.microsoft.com/en-us/fabric/data-science/media/data-agent-ontology-as-context/view-run-steps.png)

[![](../assets/icons/file.svg) 报告原文](https://learn.microsoft.com/fabric/data-science/data-agent-ontology-sources) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回页首](#top)

<a id="group-i11"></a>

## OpenAI

<a id="i11"></a>

**[Inside OpenAI’s in-house data agent](https://openai.com/index/inside-our-in-house-data-agent/)**

报告 · OpenAI

相似数据表可能只在流量范围上有差别，单看字段和历史查询很难选对。OpenAI 的内部数据智能体用 Codex 追溯建表代码，每天将提取的口径、表使用记录和专家注释合并建索引。分析时按需检索，遇到意外空结果就检查连接和筛选条件，修正后重试。团队用人工编写的参考 SQL 及其执行结果持续检查回归。

[![Inside OpenAI’s in-house data agent · 核心图](../assets/reports/I11.png)](https://images.ctfassets.net/kftzwdyauwt9/1ZQ17A7DpqoQwM5FY5mPQb/db3ec91b07b5c4760d212fb918df53f7/oai_in-house_data_agent_How_it_works_desktop-light.svg?w=1800&fm=png)

[![](../assets/icons/file.svg) 报告原文](https://openai.com/index/inside-our-in-house-data-agent/) · [中文原文](https://openai.com/zh-Hans-CN/index/inside-our-in-house-data-agent/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

<a id="i21"></a>

**[Now everyone can put data to work](https://openai.com/index/put-data-to-work/)**

报告 · OpenAI

ChatGPT Work 的 Data agent 让业务人员在对话中追查指标变化。它结合获准连接的数据源和企业文档，借助 dbt、已有 BI 看板等提供的指标定义和数据关系解释结果，查询沿用连接账户的表、行、列权限。用户可追问并查看证据，把分析转成团队能编辑、刷新和共享的交互式看板。

[![](../assets/icons/file.svg) 报告原文](https://openai.com/index/put-data-to-work/) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回页首](#top)

<a id="group-i08"></a>

## Oracle

<a id="i08"></a>

**[Best Practices for SQL Generation with Select AI](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html)**

报告 · Oracle

Oracle Select AI 指南区分了两类多表查询问题。模型看不到表间关系时，可在 AI 配置中开启主外键元数据。若模型仍反复选错连接条件，可从 V$SQL 找出常用连接，按业务规则写入视图，并把常用指标公式定义为视图列。大型数据库还可按问题检索相关对象，给用户提问和模型回复留出上下文空间。

[![](../assets/icons/file.svg) 报告原文](https://docs.oracle.com/en/database/oracle/oracle-database/26/selai/best-practices-for-select-ai-sql-generation.html) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md)

---

[↑ 返回页首](#top)

<a id="group-i07"></a>

## Palantir

<a id="i07"></a>

**[AIP Analyst • Capabilities](https://www.palantir.com/docs/foundry/aip-analyst/capabilities)**

报告 · Palantir

Palantir AIP Analyst 可按名称、别名或描述查找本体中的对象类型，沿关系查找关联对象，形成对象集后执行分组聚合或 SQL 查询。需要分析底层数据时，可按对象类型找到支撑数据集，将查询结果接入后续 SQL。用户能逐项开关工具，智能体也能按类别调整工具，并在问题含糊时追问。

[![AIP Analyst • Capabilities · 核心图](../assets/reports/I07.png)](https://www.palantir.com/docs/resources/foundry/aip-analyst/aip-analyst-tools.png)

[![](../assets/icons/file.svg) 报告原文](https://www.palantir.com/docs/foundry/aip-analyst/capabilities) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md)

---

[↑ 返回页首](#top)

<a id="group-i01"></a>

## Snowflake

<a id="i01"></a>

**[Cortex Analyst Verified Query Repository](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository)**

报告 · Snowflake

Snowflake Cortex Analyst 将用户问题和经核验的 SQL 成对保存在语义模型的 verified_queries 中。SQL 必须引用模型定义的逻辑表和列，以便沿用模型中的指标口径。维护者检查查询及结果，修正并重跑后再保存。遇到相似问题时，系统参考库中示例生成 SQL，调用方可从 API 响应的 confidence 字段追溯所用示例。

[![](../assets/icons/file.svg) 报告原文](https://docs.snowflake.com/en/user-guide/views-semantic/verified-query-repository) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md)

---

<a id="i09"></a>

**[Cortex Analyst evaluations](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations)**

报告 · Snowflake

Snowflake 用语义视图中的已验证查询评测 Cortex Analyst。为避免直接命中参考答案，系统从临时视图中移除入选的问句与 SQL，保留其余示例引导生成。评判模型对照生成查询与参考查询的执行结果打分。修改语义视图后，团队可在同一题集上复测，逐条检查哪些原先答对的问题改后答错了。

[![](../assets/icons/file.svg) 报告原文](https://docs.snowflake.com/en/user-guide/snowflake-cortex/cortex-analyst-evaluations) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回页首](#top)

<a id="group-i24"></a>

## Uber

<a id="i24"></a>

**[QueryGPT – Natural Language to SQL Using Generative AI](https://www.uber.com/us/en/blog/query-gpt/)**

报告 · Uber

随着 QueryGPT 收录的表和 SQL 示例增多，Uber 发现，直接用用户问题检索相似表结构和示例时，生成的 SQL 准确率下降。团队改为先按业务意图缩小检索范围，再让用户确认候选表，最后裁去宽表中的无关字段。评测时，团队还用人工核定的意图和表替换系统的选择，检查在输入正确的条件下，生成器仍会犯哪些错。

[![QueryGPT – Natural Language to SQL Using Generative AI · 核心图](../assets/reports/I24.png)](https://tb-static.uber.com/prod/udam-assets/5ea07979-5144-470c-917e-21e634154bdd.png)

[![](../assets/icons/file.svg) 报告原文](https://www.uber.com/us/en/blog/query-gpt/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/query-generation.svg" width="18" height="18" align="absmiddle" alt=""> 查询生成](topics/query-generation.md) · [<img src="../assets/icons/agentic-analytics.svg" width="18" height="18" align="absmiddle" alt=""> 执行与分析](topics/agentic-analytics.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

---

[↑ 返回页首](#top)

<a id="group-i23"></a>

## nao

<a id="i23"></a>

**[How to Build Your In-House Analytics Agent Fully with Open Source](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/)**

报告 · nao

nao 的自建分析智能体指南建议从一个高频业务问题和 5 至 10 张表起步，整理表结构、样本行、dbt 模型、关联规则和指标口径。团队把真实问题和参考 SQL 配成测试用例，每次改动上下文后重跑，比较各类问题的准确率、耗时和成本。若移除规则文件后表现更好，就清理或重写规则。上线后再把失败对话补入测试集。

[![](../assets/icons/file.svg) 报告原文](https://getnao.io/blog/build-open-source-analytics-agent-text-to-sql/) · [<img src="../assets/icons/understanding.svg" width="18" height="18" align="absmiddle" alt=""> 数据理解](topics/understanding.md) · [<img src="../assets/icons/reliability.svg" width="18" height="18" align="absmiddle" alt=""> 可信、安全与评测](topics/reliability.md)

相关项目 [nao](projects.md#o20)

---

[↑ 返回页首](#top)
