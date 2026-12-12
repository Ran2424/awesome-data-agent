"""Build both README lists from the public topic taxonomy and catalog links."""
from collections import defaultdict

from navigation import TASKS, TOPICS

LIBRARY = {"paper": ("论文", "Papers"), "report": ("报告", "Reports"),
           "project": ("开源项目", "Projects"), "benchmark": ("数据集与评测", "Benchmarks"),
           "resource": ("学习资源", "Guides")}
EXAMPLES = {
    "understanding": ("选库选表 · 字段匹配 · 指标口径", "Find tables · Match fields · Define metrics"),
    "query-generation": ("生成 SQL · 表格问答 · 候选选择", "Write SQL · Analyze tables · Rank queries"),
    "agentic-analytics": ("澄清需求 · 跨库分析 · 可视化", "Plan tasks · Join data · Build charts"),
    "reliability": ("结果核验 · 错误诊断 · 权限管理", "Verify results · Fix SQL · Audit access"),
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
    summary = (r.get("brief_zh") or r.get("abstract") or r.get("summary")) if zh else r["summary_en"]
    pub = r.get("publication", {})
    citation = " ".join(str(v) for v in (pub.get("venue") or r.get("organization"),
                                         pub.get("year") or r.get("first_public")) if v)
    links = [detail(r, citation or ("详情" if zh else "Details"))]
    for target in related:
        label = ("代码" if zh else "Code") if target["type"] == "project" else target["title"]
        if label == title:
            label = "评测" if zh else "Benchmark"
        links.append(detail(target, label))
    return f"- [{title}]({r['source']}) — {summary} <sub>{' · '.join(links)}</sub>"


def homepage(entries, zh):
    lang = 0 if zh else 1
    description = ("用数据智能体查数据、算指标、验证结果。" if zh else
                   "How data agents interpret business metrics, query data and verify results.")
    switch = "[English](README.md)" if zh else "[简体中文](README.zh-CN.md)"
    start = ("[综述与教程](#guides) · [系统案例](docs/systems.md) · [资料索引](#library)" if zh else
             "[Surveys](#guides) · [Systems](docs/systems.md) · [Library](#library)")
    lines = ['<h1 align="center">Awesome Data Agent</h1>', "",
             f'<p align="center">{description}</p>', "",
             '<a id="top"></a>', "", "### 领域入门" if zh else "### Getting Started", "",
             f"{start} · {switch}", "", "---", "",
             "### 核心研究主题" if zh else "### Research Topics", ""]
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
              " · ".join(f"[{label[lang]}](docs/{kind}s.md)" for kind, label in LIBRARY.items()), "",
              ("按任务浏览　" if zh else "") + " · ".join(
                  f"[{label.removeprefix('数据') if zh else key.title()}](docs/tasks/{key}.md)" for key, label in TASKS.items()), ""]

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
    guides, other = [], []
    for rid, r in entries.items():
        if rid in attached:
            continue
        browse = r.get("browse", {})
        topics = browse.get("topics", {})
        key = topics.get("primary") or next(iter(topics.get("secondary", [])), None)
        if browse.get("guide"):
            guides.append(r)
        elif key:
            tag = next(t for t in browse["tags"] if t in TOPICS[key]["tags"])
            groups[tag].append(r)
        else:
            other.append(r)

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
    if other:
        lines += ["", "### 论文检索与扩展阅读" if zh else "### Literature Search & Further Reading", "",
                  " · ".join(detail(r, name(r, zh)) for r in other)]
    lines += ["", f"{back} · {switch} · " + ("[参与维护](CONTRIBUTING.md)" if zh else
              "[Contribute](https://github.com/Ran2424/awesome-data-agent/issues/new/choose)")]
    return lines
