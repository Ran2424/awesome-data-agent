"""Build both README lists from the public topic taxonomy and catalog links."""
from collections import defaultdict

from navigation import TASKS, TOPICS

LIBRARY = {"paper": ("论文", "Papers"), "report": ("报告与文档", "Reports & Docs"),
           "project": ("开源项目", "Open Source"), "benchmark": ("数据集与评测基准", "Datasets & Benchmarks"),
           "resource": ("学习与检索", "Learning & Search")}
TYPE_ICONS = {"paper": ("book", "论文", "Paper"), "project": ("code", "项目", "Project"),
              "report": ("graph-bar-horizontal", "报告", "Report"), "benchmark": ("check-circle", "评测", "Benchmark")}
EXAMPLES = {
    "understanding": ("数据发现 · 模式链接 · 上下文工程 · 语义层",
                      "Data discovery · Schema linking · Context engineering · Semantic layers"),
    "query-generation": ("Text-to-SQL · 表格推理与问答 · 查询改写与编译",
                         "Text-to-SQL · Table reasoning and QA · Query rewriting and compilation"),
    "agentic-analytics": ("任务规划 · 工具调用 · 多源分析 · 数据可视化",
                          "Task planning · Tool use · Multi-source analysis · Visualization"),
    "reliability": ("结果验证 · 错误诊断 · 访问控制 · 评测基准",
                    "Result verification · Error diagnosis · Access control · Benchmarks"),
}
TAG_LABELS = {
    "data-discovery": "Finding data", "schema-linking": "Matching tables and columns",
    "value-linking": "Matching stored values", "context-engineering": "Retrieving rules and examples",
    "semantic-layer": "Defining business metrics", "ontology": "Connecting business entities",
    "text-to-sql": "Text-to-SQL", "table-reasoning": "Answering questions over tables",
    "complex-sql": "Complex queries", "query-compilation": "Rewriting and compiling queries",
    "model-training": "Training models and generating data", "candidate-search": "Choosing a query",
    "exploration": "Exploring databases with tools", "orchestration": "Planning and coordinating agents",
    "interaction": "Clarifying requests", "memory": "Reusing past experience",
    "analytics": "Business analysis and visualization", "multi-source": "Combining data sources",
    "data-science": "Data science and modeling", "verification": "Verifying results",
    "uncertainty": "Deciding when to abstain", "debugging": "Diagnosing and fixing errors",
    "governance": "Permissions and business rules", "efficiency": "Cost and performance",
    "evaluation": "Evaluation and monitoring",
}


def name(r, zh):
    return r.get("short_title") or (r["title"] if zh else r.get("title_en", r["title"]))


def detail(r, label):
    return f"[{label}](docs/{r['type']}s.md#{r['id'].lower()})"


def item(r, related, zh):
    title = name(r, zh)
    icon = ""
    if r["type"] in TYPE_ICONS:
        filename, cn, en = TYPE_ICONS[r["type"]]
        kind = cn if zh else en
        icon = (f' <img src="assets/icons/{filename}.svg" width="14" height="14" '
                f'align="absmiddle" alt="{kind}" title="{kind}">')
    summary = r["brief_zh"] if zh else r["summary_en"]
    pub = r.get("publication", {})
    citation = "&nbsp;".join(str(v) for v in (pub.get("venue") or r.get("organization"),
                                              pub.get("year") or r.get("first_public")) if v)
    if not citation:
        citation = "GitHub" if r["source"].startswith("https://github.com/") else ("原文" if zh else "Source")
    links = [f"[{citation}]({r['source']})"]
    for target in related:
        label = ("代码" if zh else "Code") if target["type"] == "project" else target["title"]
        if label == title:
            label = "评测" if zh else "Benchmark"
        links.append(detail(target, label))
    return f"- {detail(r, title)}{icon} — {summary} <sub>{' · '.join(links)}</sub>"


def overview(zh):
    foundation, workflow, retry = (("数据基础", "查询与分析", "修正计划") if zh else
                                   ("Data foundations", "Querying and analysis", "Revise the plan"))
    return [
        "```mermaid", "flowchart TB",
        f'  subgraph data["{foundation}"]',
        "    direction LR",
        '    M("数据管理<br/>监控与诊断数据库") ~~~ P("数据准备<br/>清洗与转换数据")' if zh else
        '    M("Data management<br/>Monitor databases") ~~~ P("Data preparation<br/>Clean and transform data")',
        "  end",
        f'  subgraph agent["{workflow}"]',
        "    direction LR",
        '    A("01 数据理解<br/>选表、确认指标口径")' if zh else '    A("01 Grounding<br/>Identify tables and metrics")',
        '    B("02 查询生成<br/>将问题转化为 SQL")' if zh else '    B("02 Query generation<br/>Translate requests into SQL")',
        '    C("03 自主执行<br/>调用工具、分析结果")' if zh else '    C("03 Agentic execution<br/>Run tools and analyze data")',
        "    A --> B --> C",
        "  end",
        '  D("04 可信性与评测<br/>核验结果、定位错误")' if zh else
        '  D("04 Evaluation<br/>Verify results, trace errors")',
        "  data --> agent --> D",
        f"  D -. {retry} .-> agent",
        "  style data fill:#f6f8fa,stroke:#b6c4d1,color:#34455b",
        "  style agent fill:#eff6ff,stroke:#81aae3,color:#173d73",
        "  classDef source fill:#fff,stroke:#91a4b7,color:#253850",
        "  classDef step fill:#fff,stroke:#5284ce,color:#163f78",
        "  class M,P source", "  class A,B,C step",
        "  style D fill:#e2f7f0,stroke:#309882,color:#075e52",
        "  linkStyle 1,2 stroke:#5284ce,stroke-width:1.5px",
        "```", "",
    ]


def homepage(entries, zh):
    lang = 0 if zh else 1
    description = ("精选数据智能体领域的研究论文、开源项目、评测基准与工业实践。" if zh else
                   "Curated papers, open-source projects, benchmarks and industry case studies on data agents.")
    definition = ("在数据管理、准备、查询与分析中，数据智能体能自主规划任务步骤，调用工具执行 SQL 或 Python 代码，"
                  "并根据执行结果调整计划。" if zh else
                  "Data agents break complex tasks into steps, run SQL or Python with tools, and adjust their plans "
                  "based on the results. These tasks range from data management and preparation to querying and analysis.")
    switch = "[English](README.md)" if zh else "[简体中文](README.zh-CN.md)"
    languages = ('<a href="README.md">English</a> · <strong>简体中文</strong>' if zh else
                 '<strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>')
    start = ("从[综述与教程](#guides)了解主要方法，或在[系统与工业实践](docs/systems.md)中查看 "
             "Uber 如何选表、DoorDash 如何核验指标。" if zh else
             "Start with [surveys and tutorials](#guides) or explore [case studies from Uber and DoorDash](docs/systems.md).")
    lines = ['<h1 align="center">Awesome Data Agent</h1>', "",
             f'<p align="center">{languages}</p>', "",
             f'<p align="center">{description}</p>', "",
             definition, "",
             '<a id="top"></a>', "", "### 领域入门" if zh else "### Getting Started", "",
             start, "", "### 数据智能体全景图" if zh else "### Data Agents at a Glance", ""]
    lines += overview(zh)
    lines += ["### 核心研究主题" if zh else "### Research Topics", ""]
    labels = {key: t["name" if zh else "en"] for key, t in TOPICS.items()}
    areas = []
    for i, (key, topic) in enumerate(TOPICS.items(), 1):
        if topic.get("area") == "related":
            areas.append(f"[{labels[key]}](#{key})")
        else:
            lines += [f"{i:02}　**[{labels[key]}](#{key})**<br>",
                      "　　" + EXAMPLES[key][lang], ""]
    lines += ["### 扩展领域" if zh else "### Related Areas", "", " · ".join(areas), "",
              '<a id="library"></a>', "", "### 资料索引" if zh else "### Resource Library", "",
              ("按任务浏览可跨主题查找资料。例如，数据查询涵盖选表、SQL 生成和结果验证。" if zh else
               "One task can span several topics. Querying covers table selection, SQL generation and verification."), "",
              ("**按类型**　" if zh else "**By type**　") + " · ".join(
                  f"[{label[lang]}](docs/{kind}s.md)" for kind, label in LIBRARY.items()), "",
              ("**按任务**　" if zh else "**By task**　") + " · ".join(
                  f"[{label if zh else key.title()}](docs/tasks/{key}.md)" for key, label in TASKS.items()), ""]

    related = defaultdict(list)
    attached = set()
    for r in entries.values():
        if r["type"] == "paper":
            for rel in r.get("relations", []):
                if rel["type"] in {"has_official_implementation", "introduces_benchmark"}:
                    target = rel["target"]
                    related[r["id"]].append(entries[target])
                    attached.add(target)

    groups = defaultdict(list)
    guides, learning = [], []
    for rid, r in entries.items():
        if rid in attached:
            continue
        browse = r.get("browse", {})
        topics = browse.get("topics", {})
        key = topics.get("primary") or next(iter(topics.get("secondary", [])), None)
        if browse.get("guide"):
            if r["type"] == "resource":
                learning.append(r)
            else:
                guides.append(r)
        elif key:
            tag = next(t for t in browse["tags"] if t in TOPICS[key]["tags"])
            groups[tag].append(r)

    back = "[↑ 返回目录](#top)" if zh else "[↑ Back to contents](#top)"
    for key, topic in TOPICS.items():
        lines += [f'<a id="{key}"></a>', "", f"## {labels[key]}", ""]
        for tag, label in topic["tags"].items():
            if not groups[tag]:
                continue
            if len(topic["tags"]) > 1:
                lines += [f"### {label if zh else TAG_LABELS[tag]}", ""]
            lines += [item(r, related[r["id"]], zh) for r in groups[tag]] + [""]
        index = "查看全部相关资料" if zh else "Full topic index"
        lines += [f"[{index}](docs/topics/{key}.md) · {back}", ""]
    lines += ['<a id="guides"></a>', "", "## 综述与教程" if zh else "## Surveys & Tutorials", ""]
    lines += [item(r, related[r["id"]], zh) for r in guides]
    if learning:
        lines += ["", "### 其他学习资料" if zh else "### Other Learning Resources", ""]
        lines += [item(r, [], zh) for r in learning]
    lines += ["", f"{back} · {switch} · " + ("[参与维护](CONTRIBUTING.md)" if zh else
              "[Contribute](https://github.com/Ran2424/awesome-data-agent/issues/new/choose)")]
    return lines
