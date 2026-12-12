"""Build the public reading guides and indexes from the reviewed catalog."""
from collections import defaultdict
import re
from check import ROOT, TYPES, load_catalog
from navigation import TASKS, figure_link, navigation, paper_card, summary_lines, topic_links

RELATIONS = {"has_official_implementation": "配套实现", "introduces_benchmark": "提出评测",
             "evaluated_on": "使用评测", "describes_system": "相关项目",
             "extended_by": "后续工作", "documented_by": "技术文档"}
BASIS = {"abstract": "摘要", "abstract_and_intro": "摘要与引言", "fulltext": "全文",
         "official_page": "官方原文", "readme": "README", "paper_sections": "论文选读"}


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def link(r, prefix="", title=None):
    return f"[{title or r['title']}]({prefix}{r['type']}s.md#{r['id'].lower()})"


def build(root=ROOT):
    entries = load_catalog(root)
    docs = root / "docs"
    groups = {kind: [r for r in entries.values() if r["type"] == kind] for kind in TYPES}
    updated = max((str(r["checked_at"]) for r in entries.values()), default="—")
    home = ["# Awesome Data Agent", "",
            "**Data Agents · SQL Agents · Text-to-SQL · Agentic Analytics**", "",
            "从自然语言提问到可核对的分析结果，数据智能体如何选表、理解指标、执行查询并验证答案？"
            "这里按研究问题整理中英文原始资料，配有中文摘要、实现说明和来源链接。", "",
            f"**{len(entries)} 条资料**　最近核对 {updated}　"
            "[领域入门](#领域入门) · [系统案例](docs/systems.md) · [提交资料](CONTRIBUTING.md)", "",
            " | ".join(f"[{label}](docs/{k}s.md)" for k, label in TYPES.items()),
            " | ".join([":---:"] * len(TYPES)),
            " | ".join(str(len(items)) for items in groups.values()), ""]
    paths = [
        ("怎样在相似的表中选对数据？", [("P16", "LinkAlign 论文"), ("O15", "选库与字段匹配代码"),
                              ("I24", "Uber 如何让用户确认候选表")]),
        ("怎样让智能体理解业务口径？", [("I11", "OpenAI 如何追溯建表代码"), ("O02", "WrenAI 语义模型"),
                              ("I15", "DoorDash 如何核验指标")]),
        ("SQL 能运行，答案就对吗？", [("P66", "DiagSQL 错误诊断"), ("O36", "诊断与改写代码"),
                             ("B07", "BIRD-INTERACT 交互评测")]),
    ]
    home += ["## 从一个问题开始", ""]
    for question, steps in paths:
        refs = [link(entries[i], "docs/", label) for i, label in steps if i in entries]
        if refs:
            home += [f"**{question}**", "", " → ".join(refs), ""]
    home += navigation(entries.values(), docs)
    home += ["## 按数据任务浏览", "", " · ".join(
        f"[{name} ({sum(k in r.get('browse', {}).get('tasks', []) for r in entries.values())})](docs/tasks/{k}.md)"
        for k, name in TASKS.items()), "",
        "同一条资料可以涉及多个任务。论文年份以所列版本为准，项目说明对应链接中的代码版本。", "",
        "## 参与维护", "",
        "欢迎[提交新资料或纠错](CONTRIBUTING.md)。每项资料在 [data](data/) 中维护一次，"
        "首页与各索引从同一份记录生成。收录不代表推荐或独立复现实验。"]
    write(root / "README.md", home)

    related = defaultdict(list)
    for r in entries.values():
        for rel in r.get("relations", []):
            target = entries[rel["target"]]
            related[r["id"]].append(RELATIONS[rel["type"]] + " " + link(target))
            related[target["id"]].append(TYPES[r["type"]] + " " + link(r))

    for kind, records in groups.items():
        lines = [f"# {TYPES[kind]} · {len(records)}", "", "[首页](../README.md) · [系统案例](systems.md)", ""]
        if kind == "paper":
            records.sort(key=lambda r: r.get("publication", {}).get("year", 0), reverse=True)
        sections = defaultdict(list)
        for r in records:
            if kind == "paper":
                key = str(r.get("publication", {}).get("year", "年份待核"))
            elif kind == "report":
                key = r.get("organization", "其他")
            else:
                key = ""
            sections[key].append(r)
        if kind == "report":
            sections = dict(sorted(sections.items()))
        if kind in ("report", "paper"):
            lines += [" · ".join(f"[{k} ({len(v)})](#group-{v[0]['id'].lower()})"
                               for k, v in sections.items()), ""]
        elif kind in ("project", "benchmark", "resource"):
            lines += [" · ".join(f"[{r['title']}](#{r['id'].lower()})" for r in records), ""]
        for heading, group in sections.items():
            if heading:
                lines += [f'<a id="group-{group[0]["id"].lower()}"></a>', "", f"## {heading}", ""]
            for r in group:
                rid = r["id"]
                lines += [f'<a id="{rid.lower()}"></a>', ""]
                topics = topic_links(r, "topics/")
                if kind == "paper":
                    lines += paper_card(r, extra=topics, preview_dir=root / "assets" / "papers")
                else:
                    lines += [f"**[{r['title']}]({r['source']})**", ""] + summary_lines(r)
                    refs = f"[{'仓库' if kind == 'project' else '原文'}]({r['source']})"
                    if "source_zh" in r:
                        refs += f" · [中文原文]({r['source_zh']})"
                    if "revision" in r:
                        refs += f" · [核读版本 {r['revision'][:7]}]({r['source']}/tree/{r['revision']})"
                    lines += [f"{refs}{figure_link(r)} · {rid}", ""]
                if related[rid]:
                    lines += [" · ".join(related[rid]), ""]
                if kind != "paper":
                    meta = f"核读 {r['checked_at']} · {BASIS[r['content_basis']]}"
                    lines += [" · ".join(filter(None, [topics, meta])), ""]
                lines += ["---", ""]
        write(docs / f"{kind}s.md", lines)

    for task, label in TASKS.items():
        lines = [f"# {label}", "", "[首页](../../README.md)", ""]
        for kind, records in groups.items():
            matches = [r for r in records if task in r.get("browse", {}).get("tasks", [])]
            if matches:
                lines += [f"## {TYPES[kind]} · {len(matches)}", ""]
                lines += [f"- {link(r, '../')} · {r['id']}" for r in matches] + [""]
        write(docs / "tasks" / f"{task}.md", lines)


def check_links(root=ROOT):
    pages = [root / "README.md", root / "CONTRIBUTING.md", *(root / "docs").rglob("*.md")]
    anchors = {}
    for page in pages:
        text = page.read_text(encoding="utf-8")
        ids = re.findall(r'<a id="([^"]+)">', text)
        if len(ids) != len(set(ids)):
            raise ValueError(f"{page} 存在重复锚点")
        anchors[page] = set(ids) | set(re.findall(r"^#+ (.+)$", text, re.M))
    for page in pages:
        for link in re.findall(r"\]\(([^)]+)\)", page.read_text(encoding="utf-8")):
            if link.startswith(("https://", "http://")):
                continue
            path, _, anchor = link.partition("#")
            target = (page.parent / path).resolve() if path else page
            if (not target.is_relative_to(root) or not target.exists()
                    or (anchor and anchor not in anchors.get(target, set()))):
                raise ValueError(f"{page} 链接无效 {link}")


if __name__ == "__main__":
    build()
    check_links()
