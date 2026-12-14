# 收录与维护

本目录收集研究或实现数据管理、准备、查询和分析任务的论文、系统、评测及技术资料。相关基础工作、综述与检索资源也可收录。通用工具需说明与数据任务的具体联系。收录不代表推荐。

## 提交方式

- **推荐资料或纠错**　[新建 Issue](https://github.com/Ran2424/awesome-data-agent/issues/new/choose)，给出题名、原始来源和简短说明。纠错请附编号与原文位置。
- **直接贡献**　修改相应的 YAML，按文末命令校验并生成页面，将数据与生成结果放在同一个 Pull Request。英文首页 README.md、中文首页 README.zh-CN.md 和浏览页均由脚本生成，请勿直接编辑。

## 收录一项资料

在相应的 `data/*.yaml` 列表中增加记录。编号须在同类现有最大编号之后顺延，先核对历史别名。一个对象一条记录，预印本与正式版尽量沿用同一 ID，论文和对应代码分开建档。先按 DOI、arXiv、出版标识或仓库身份查重。题名相似、链接相同的条目需确认身份后再合并。

| 文件 | 编号 | 收录对象 |
| --- | --- | --- |
| papers.yaml | P | 论文、综述和预印本 |
| reports.yaml | I | 工业报告、技术文章、白皮书和官方文档 |
| projects.yaml | O | 可运行的项目、研究实现、模型及评测工具 |
| benchmarks.yaml | B | 数据集、任务、评测协议与环境 |
| resources.yaml | W | 教程、课程、论文清单和检索资源 |

示例记录仅说明格式。提交时使用实际核验日期。

```yaml
- id: P16
  type: paper
  title: "LinkAlign: Scalable Schema Linking for Real-World Large-Scale Multi-Database Text-to-SQL"
  source: https://aclanthology.org/2025.emnlp-main.51/
  publication: {venue: EMNLP, year: 2025}
  code_url: https://github.com/Satissss/LinkAlign
  abstract: 多个数据库里常有名称相近的表和字段。LinkAlign 根据用户问题反复检索候选库，利用检索结果改写问题并补查，过滤无关库，再从目标库中选出表和字段，供下游模型生成 SQL。各步骤既可按固定流程执行，也可由多个智能体协作完成。
  brief_zh: 根据检索结果改写问题，从多个相似数据库中选出目标表和字段。
  summary_en: Rewrites a question using retrieval feedback to find the right database, tables and columns.
  content_basis: abstract_and_intro
  checked_at: '2026-12-12'
  browse:
    topics:
      primary: understanding
      secondary: []
    tags: [schema-linking, data-discovery]
    tasks: [querying]
```

所有条目必填 `id`、`type`、`title`、`source`、`content_basis`、`checked_at`、`brief_zh` 和 `summary_en`。论文另填 `abstract`，其他类型另填 `summary`，用于详情页。

**首页一句话简介**　中文首页使用 `brief_zh`，英文首页使用 `summary_en`。各用一句话说明具体做法、用途或评测对象，保留一个能区分该条目的细节，避免重复标题或整段复制详情。可用 `short_title` 指定中英文通用的简称，题名含中文时可用 `title_en` 提供英文名。

论文摘要用 2–4 句中文交代研究问题、方法和输出。对照正文的实验与结论，避免照译原摘要。会议或期刊与年份填在 `publication`。只有预印本时写 arXiv 与所读版本年份。`code_url` 只填作者指明的实现地址。缺项可省略。

[CCF A 论文页](docs/ccf-a.md)按[第七版目录](https://www.ccf.org.cn/Academic_Evaluation/By_category/2026-03-31/870181.shtml)从论文库生成。核对发表形式后再填会议名。主会长文可省略 `publication.format`，短文、演示、教程分别填 `short`、`demo`、`tutorial`，形式待核填 `unknown`。Findings 和 Workshop 保留完整会刊名。新增会议或目录换版时，在 [build.py](scripts/build.py) 核对会议名单与别名。

`content_basis` 记录阅读范围，可写 abstract、abstract_and_intro、paper_sections、fulltext、official_page、readme。依据论文中的任务定义和评分章节核对评测时用 paper_sections，并关联提出该评测的论文。仅核对原摘要时用 abstract。报告说明适用场景与做法，项目说明功能与架构，基准说明任务输入、可用工具、交付物和判分条件。版本之间的指标和公开范围有差异时分开说明。学习资源说明覆盖范围、如何检索和可取得的材料。项目核对具体提交中的文档或源码，用 `revision` 记录 GitHub 提交的完整版本号。报告可在 `organization` 填发布机构，在 `source_zh` 填中文官网。

可补 aliases、authors、organization、first_public、publication、identifiers、license、methods。首次公开、正式发表和本次核对的时间分开记录，未说明的信息可留空。项目代码、数据和权重的许可需分别确认。

每条资料至多关联一张图。优先用 `figure_source` 链接原图或公开 PDF 所在页，例如 `https://aclanthology.org/2025.emnlp-main.51.pdf#page=4`。页码按 PDF 文件从 1 起算。确认原出处、图意和访问权限后再填写。

论文索引支持直接展示核心图。可在论文记录中用 `figure_note` 补充读图说明，指出图号并说明图中的关键步骤或对比。配图和读图说明只在详情页展示，首页不展示。将已核对、可公开的单张 PNG 保存为 `assets/papers/<编号>_fig<图号>.png`，例如 `assets/papers/P16_fig1.png`。生成后图片显示在中文摘要下方，点击可跳到 `figure_source` 所指的原文页。未填写时跳到论文来源。请保留完整图例和图注，不要上传整篇 PDF 或解析目录。

没有仓库内配图时，如需嵌入外部图片，可改用 `figure_url`，填一张已核对、允许公开展示的 HTTPS 图片直链。生成页面时在简介下方显示。没有合适的图就省略该字段。不要填写网页、PDF、临时签名链接或本地路径。校验脚本离线运行，收录前需实际打开原图核对。

## 研究主题与子主题

中英文首页按四个核心主题、16 个二级方向和两个扩展领域组织。每条资料只展示一次，保留简介与来源。论文通过 `has_official_implementation` 或 `introduces_benchmark` 关联的代码与评测，紧随论文展示，计入该方向的资料数。它们在详情页仍按各自的技术标签检索。无标签且未标记为入门的资料列在“学术检索与通用资源”。

论文和报告索引仍按年份和机构分组。主主题至多一个，辅助主题可多选，两者不可重复。用 [taxonomy.yaml](config/taxonomy.yaml) 中的键填写。四个核心入口为 understanding（数据理解）、query-generation（查询生成）、agentic-analytics（自主执行与分析）、reliability（可信性、安全性与评测）。扩展领域为 preparation（数据准备）、management（数据管理）。

- 论文按研究问题，报告按工程内容，项目按实现功能，基准按评测对象。Spider 2.0 可将 complex-sql 与 orchestration 分别关联查询生成和自主执行。评测指标设计本身才归入 evaluation。
- 每个选中主题须在 `browse.tags` 中有对应标签。技术标签使用词表中的标签 ID，按相关性排列。在 docs/topics/ 的每个主题页只展示一次正文，其余匹配位置提供页内链接。标签是导航标注，作者明示的方法另记在 methods。
- 综合系统可填 `primary: null` 和多个辅助主题。没有明确研究主题时可省略 topics 和 tags。原始简介和核读依据单独维护。
- `browse.system` 可填写系统或工程案例名称，同名记录合并展示。综述、教程和领域资料入口可加 `browse.guide: true`。这两个字段独立于主题和任务。
- 标记为入门的 `resource` 条目在首页“其他学习资料”中显示，其余入门条目列在“综述与教程”。会议目录、论文库和检索平台也收录在[学习与检索资源](docs/resources.md)，无需添加入门标记。

### 怎样选择首标签

先选最能解释工作主要贡献的研究问题。除入门和随论文展示的资料外，首页取主主题中第一个匹配的技术标签，按 `sections` 映射到一个方向。没有主主题时取首个辅助主题。综述与教程在入门区展示。主题详情页保留所有技术标签和交叉引用。

例如 LinkAlign 在首页归入“数据定位与匹配”，可从“数据库结构匹配”等技术标签检索。新增方向时，先确认研究问题独立、与相邻方向边界清楚、有代表性资料且标题易懂。每个核心技术标签只属于一个首页方向。在 [taxonomy.yaml](config/taxonomy.yaml) 调整 `sections` 即可合并或拆分方向，保留原 `tags` 和标签 ID。

| 判断依据 | 对应标签 |
| --- | --- |
| 找到数据源、匹配表列与连接路径、定位实际存储值 | 依次对应 `data-discovery`、`schema-linking`、`value-linking` |
| 定义指标、维度和关联规则，或将这些定义转换成可执行查询 | 前者用 `semantic-layer`，后者用 `query-compilation`。WrenAI 同时涉及两项 |
| 从自然语言生成 SQL，或在解码时检查语法和字段引用 | `text-to-sql`，如 Seq2SQL、PICARD |
| 拆分多表、嵌套与聚合计算，再组合查询 | `complex-sql`，如 SGU-SQL |
| 搜索多条查询路径或为候选 SQL 排序 | `candidate-search`，如 Alpha-SQL、JudgeSQL |
| 选择下一步行动、获取数据、澄清需求或复用经验 | 按机制选 `orchestration`、`exploration`、`interaction` 或 `memory`。业务分析、多源分析和建模另按实际任务标注 |
| 核验单次结果、定位并修复错误、评测整个系统或监测运行情况 | 分别用 `verification`、`debugging`、`evaluation` |
| 约束访问权限、保护隐私、限制工具操作或审计数据使用 | `governance`。仅提到企业场景或提供只读示例不足以标注安全治理 |

## 任务标签

- `management` 诊断、运维、配置调优和数据库执行性能。
- `preparation` 获取、清洗、集成与转换数据，交付可复用的数据。
- `querying` 回答明确的问题，生成、执行或修正查询，也包括查询所需的字段匹配与澄清。
- `analysis` 探索、统计、解释、可视化、建模和报告。

`browse.tasks` 仅用于编目和检索。首页和主题页按研究问题组织，构建时不生成独立的任务页。多个独立用途可以多选，通用资源可省略。不能仅凭 SQL 或 Python 推断任务，也不能凭检索、记忆等机制推断自主等级。

## 关联与检查

确认原始资料支持关联且目标已入库后，写入 `relations` 列表。每项如 `{type: has_official_implementation, target: O15}`。另支持 introduces_benchmark、evaluated_on、describes_system、extended_by 和 documented_by。

在仓库根目录使用 Python 3.10 执行以下命令。

```sh
python -m pip install -r requirements.txt
python scripts/check.py
python scripts/build.py
git status --short
```

合并前核对原始链接、题名、简介和关联对象。GitHub Actions 在 Pull Request 和主分支更新时检查数据、内部链接与生成结果是否同步。外部链接由维护者核对，遇到站点访问限制时保留可追溯的正式出处。请勿提交原始 PDF、私人阅读笔记或尚未公开的实验材料。
