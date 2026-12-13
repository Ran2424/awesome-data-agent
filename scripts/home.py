"""Build both README lists from the public topic taxonomy and catalog links."""
from collections import defaultdict

from navigation import TOPICS, topic_label

LIBRARY = {"paper": ("论文", "Papers"), "report": ("报告与文档", "Reports & Docs"),
           "project": ("开源项目", "Open Source"), "benchmark": ("数据集与评测基准", "Datasets & Benchmarks"),
           "resource": ("学习与检索", "Learning & Search")}
TYPE_ICONS = {"paper": ("book", "论文", "Paper"), "project": ("code", "项目", "Project"),
              "report": ("graph-bar-horizontal", "报告", "Report"), "benchmark": ("check-circle", "评测", "Benchmark")}
QUESTIONS = {
    "understanding": ("面对多张相似的表，如何选对字段，并从业务文档中确认指标口径？",
                      "Which tables and columns match the question, and how does the business define each metric?"),
    "query-generation": ("如何把自然语言需求转化为 SQL、语义查询或 API 请求？",
                         "How can a system turn a question into SQL, a semantic query or an API request?"),
    "agentic-analytics": ("智能体如何拆解任务、调用工具，并根据中间结果调整分析计划？",
                          "How can an agent break down a task, use tools and adapt its plan as results come in?"),
    "reliability": ("如何发现重复计数、数据遗漏或越权访问，并评测系统的可靠性？",
                    "How can we test for double counting, missing data and unauthorized access?"),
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
        '    B("02 查询生成<br/>构造可执行查询")' if zh else '    B("02 Query generation<br/>Build executable queries")',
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
    description = ("从 Text-to-SQL 到 Data Agent，持续关注数据智能体领域的研究与实践。" if zh else
                   "From Text-to-SQL to data agents, we track advances in research and practice.")
    focus = ("如何让 AI 理解数据、获取所需信息，并完成准确、可靠的数据查询与分析，是本项目关注的核心问题。"
             "从自然语言转 SQL，到结合业务知识、工具调用与执行反馈完成复杂分析，相关研究正在不断拓展数据智能体的能力与应用范围。" if zh else
             "This project explores how AI can understand data, retrieve the information it needs, and perform accurate, "
             "reliable queries and analyses. Research continues to expand the capabilities and applications of data agents. "
             "Tasks range from translating natural language into SQL to performing complex analyses that combine business "
             "knowledge, tool use, and feedback from execution.")
    scope = ("本项目持续收集和整理相关学术论文、技术报告、开源项目、数据集与评测基准，"
             "结合原始资料梳理各项工作的核心思想、技术方法与系统实现，呈现学术研究与工业实践的进展。" if zh else
             "We maintain a collection of research papers, technical reports, open-source projects, datasets, and benchmarks. "
             "Our summaries draw on the original sources to explain the key ideas, methods, and implementation details "
             "behind each contribution and show how research and industry practice are evolving.")
    switch = "[English](README.md)" if zh else "[简体中文](README.zh-CN.md)"
    languages = ('<a href="README.md">English</a> · <strong>简体中文</strong>' if zh else
                 '<strong>English</strong> · <a href="README.zh-CN.md">简体中文</a>')
    start = ("[综述与教程](#guides) · [系统与工业实践](docs/systems.md)" if zh else
             "[Surveys & Tutorials](#guides) · [Systems & Industry Case Studies](docs/systems.md)")
    lines = ['<h1 align="center">Awesome Data Agent</h1>', "",
             f'<p align="center">{languages}</p>', "",
             f'<p align="center"><strong>{description}</strong></p>', "",
             focus, "", scope, "",
             '<a id="top"></a>', "", "### 领域入门" if zh else "### Getting Started", "",
             start, "", "### 数据智能体全景图" if zh else "### Data Agents at a Glance", ""]
    lines += overview(zh)
    lines += ["### 核心研究主题" if zh else "### Research Topics", ""]
    labels = {key: topic_label(key, t["name" if zh else "en"]) for key, t in TOPICS.items()}
    areas = []
    for i, (key, topic) in enumerate(TOPICS.items(), 1):
        if topic.get("area") == "related":
            areas.append(f"[{labels[key]}](#{key})")
        else:
            lines += [f"{i:02}　**[{labels[key]}](#{key})**<br>",
                      "　　" + QUESTIONS[key][lang], ""]
    lines += ["### 扩展领域" if zh else "### Related Areas", "", " · ".join(areas), "",
              '<a id="library"></a>', "", "### 资料索引" if zh else "### Resource Library", "",
              " · ".join(f"[{label[lang]}](docs/{kind}s.md)" for kind, label in LIBRARY.items()), ""]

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
