"""Build both README lists from the public topic taxonomy and catalog links."""
from collections import defaultdict

from navigation import TAGS, TOPICS, topic_label

LIBRARY = {"paper": ("论文", "Papers"), "report": ("报告与文档", "Reports & Docs"),
           "project": ("开源项目", "Open Source"), "benchmark": ("数据集与评测基准", "Datasets & Benchmarks"),
           "resource": ("学习与检索", "Learning & Search")}
TYPE_ICONS = {"paper": ("book", "论文", "Paper"), "project": ("code", "项目", "Project"),
              "report": ("graph-bar-horizontal", "报告", "Report"), "benchmark": ("check-circle", "评测", "Benchmark")}


def name(r, zh):
    return r.get("short_title") or (r["title"] if zh else r.get("title_en", r["title"]))


def detail(r, label):
    return f"[{label}](docs/{r['type']}s.md#{r['id'].lower()})"


def item(r, zh):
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
    return f"- {detail(r, title)}{icon} — {summary} <sub>[{citation}]({r['source']})</sub>"


def home_groups(entries, zh):
    """Display each resource once, keeping official code and benchmarks with their paper."""
    children = defaultdict(list)
    attached = set()
    for r in entries.values():
        if r["type"] != "paper":
            continue
        for rel in r.get("relations", []):
            target = rel["target"]
            if rel["type"] in {"has_official_implementation", "introduces_benchmark"} and target not in attached:
                children[r["id"]].append(entries[target])
                attached.add(target)

    groups = defaultdict(list)
    for rid, r in entries.items():
        if rid in attached:
            continue
        b = r.get("browse", {})
        if b.get("guide"):
            tag = "learning" if r["type"] == "resource" else "guides"
        elif b.get("tags"):
            topic = b["topics"].get("primary") or b["topics"]["secondary"][0]
            tag = next(t for t in b["tags"] if TAGS[t] == topic)
        else:
            tag = "search"
        groups[tag].append(item(r, zh))
        groups[tag].extend("  " + item(child, zh) for child in children[rid])
    return groups


def overview(zh):
    foundation = "数据基础" if zh else "Data foundations"
    workflow = "查询与分析" if zh else "Querying and analysis"
    return [
        "```mermaid", "flowchart TB",
        f'  subgraph data["{foundation}"]',
        "    direction LR",
        '    M("数据管理<br/>监控与诊断数据库") ~~~ P("数据准备<br/>清洗与转换数据")' if zh else
        '    M("Management<br/>Monitor systems") ~~~ P("Preparation<br/>Clean data")',
        "  end",
        f'  subgraph agent["{workflow}"]',
        "    direction LR",
        '    A("01 数据理解<br/>选表、确认指标口径")' if zh else '    A("01 Grounding<br/>Match fields")',
        '    B("02 查询生成<br/>构造可执行查询")' if zh else '    B("02 Querying<br/>Generate SQL")',
        '    C("03 自主执行<br/>调用工具、分析结果")' if zh else '    C("03 Execution<br/>Analyze results")',
        "    A <--> B <--> C",
        "  end",
        '  D("04 可信性、安全性与评测<br/>检查权限、核验结果")' if zh else
        '  D("04 Trust, Security<br/>and Evaluation")',
        "  data --> agent", "  agent -.- D",
        "  style data fill:#f6f8fa,stroke:#b6c4d1,color:#34455b",
        "  style agent fill:#eff6ff,stroke:#81aae3,color:#173d73",
        "  style D fill:#e2f7f0,stroke:#309882,color:#075e52",
        "  classDef source fill:#fff,stroke:#91a4b7,color:#253850",
        "  classDef step fill:#fff,stroke:#5284ce,color:#163f78",
        "  class M,P source", "  class A,B,C step",
        "  linkStyle 1,2 stroke:#5284ce,stroke-width:1.5px",
        "```", "",
        ("权限检查、结果核验和运行监测贯穿数据理解、查询生成与执行分析。智能体可以根据结果重新选表或修改查询。" if zh else
         "Access checks, verification and monitoring span all three activities. Results can prompt an agent to "
         "revisit its choice of tables or revise a query."), "",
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
                      "　　" + topic["question" if zh else "question_en"], ""]
    lines += ["### 扩展领域" if zh else "### Related Areas", "", " · ".join(areas), "",
              '<a id="library"></a>', "", "### 资料索引" if zh else "### Resource Library", "",
              " · ".join(f"[{label[lang]}](docs/{kind}s.md)" for kind, label in LIBRARY.items()), ""]
    lines += [(f"首页共 {len(entries)} 条资料，每条只列一次。配套代码和评测列在论文下方，点击技术标签可查看跨方向的相关工作。" if zh else
               f"Each of the {len(entries)} resources appears once. Code and benchmarks sit under the papers that "
               "introduce them. Follow a technical tag to find related work across sections."), ""]

    groups = home_groups(entries, zh)
    back = "[↑ 返回目录](#top)" if zh else "[↑ Back to contents](#top)"
    label = "name" if zh else "en"
    for key, topic in TOPICS.items():
        lines += [f'<a id="{key}"></a>', "", f"## {labels[key]}", ""]
        tags = topic["tags"]
        if topic.get("area") == "related":
            lines += [row for tag in tags for row in groups[tag]] + [""]
        else:
            sections = topic["sections"]
            members = [tag for section in sections for tag in section["tags"]]
            if sorted(members) != sorted(tags):
                raise ValueError(f"{key} 的每个技术标签必须对应一个首页方向")
            sections = [{**tags[s["tags"][0]], **s} for s in sections if any(groups[t] for t in s["tags"])]
            lines += [" · ".join(f"[{s[label]}](#tag-{s['tags'][0]})" for s in sections), ""]
            for info in sections:
                keys = info["tags"]
                rows = [row for tag in keys for row in groups[tag]]
                question = info["question" if zh else "question_en"]
                lines += [f'<a id="tag-{t}"></a>' for t in keys]
                lines += ["", f"### {info[label]} · {len(rows)}", ""]
                if len(keys) == 1:
                    link = "同标签资料" if zh else "Related work"
                    lines += [f"{question} [{link}](docs/topics/{key}.md#{keys[0]})", ""]
                else:
                    links = " · ".join(f"[{tags[t][label]}](docs/topics/{key}.md#{t})" for t in keys)
                    lines += [question, "", ("技术标签　" if zh else "Technical tags · ") + links, ""]
                lines += rows + [""]
        index = "查看全部相关资料" if zh else "Full topic index"
        lines += [f"[{index}](docs/topics/{key}.md) · {back}", ""]
    lines += ['<a id="guides"></a>', "", "## 综述与教程" if zh else "## Surveys & Tutorials", ""]
    lines += groups["guides"]
    if groups["learning"]:
        lines += ["", "### 其他学习资料" if zh else "### Other Learning Resources", ""]
        lines += groups["learning"]
    if groups["search"]:
        lines += ["", "### 学术检索与通用资源" if zh else "### Academic Search & General Resources", ""]
        lines += groups["search"]
    lines += ["", f"{back} · {switch} · " + ("[参与维护](CONTRIBUTING.md)" if zh else
              "[Contribute](https://github.com/Ran2424/awesome-data-agent/issues/new/choose)")]
    return lines
