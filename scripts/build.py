"""Build the public reading guides and indexes from the reviewed catalog."""
from collections import defaultdict
import re
from check import ROOT, TYPES, load_catalog
from home import homepage
from navigation import figure_link, navigation, paper_card, resource_card, summary_lines, topic_links

RELATIONS = {"has_official_implementation": "配套实现", "introduces_benchmark": "提出评测",
             "evaluated_on": "使用评测", "describes_system": "相关项目",
             "extended_by": "后续工作", "documented_by": "技术文档"}
BASIS = {"abstract": "摘要", "abstract_and_intro": "摘要与引言", "fulltext": "全文",
         "official_page": "官方原文", "readme": "README", "paper_sections": "论文选读"}
CCF_DIRECTORY = "https://www.ccf.org.cn/Academic_Evaluation/By_category/2026-03-31/870181.shtml"
# 第七版第 35、57 页，含本库使用的论文集名称。精确匹配以区分 Findings、Demo 和 Workshop。
CCF_A_VENUES = {
    "AAAI", "ACL", "ICLR", "ICML", "NeurIPS", "CVPR", "ICCV",
    "ICDE", "SIGKDD", "SIGIR", "SIGMOD", "VLDB",
}
VENUE_ALIASES = {"KDD": "SIGKDD", "PACMMOD (SIGMOD)": "SIGMOD", "PVLDB": "VLDB"}


def write(path, lines):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text("\n".join(lines).rstrip() + "\n", encoding="utf-8")


def link(r, prefix="", title=None):
    return f"[{title or r['title']}]({prefix}{r['type']}s.md#{r['id'].lower()})"


def ccf_a_groups(records):
    years = defaultdict(list)
    for r in records:
        pub = r.get("publication", {})
        venue, year = pub.get("venue"), pub.get("year")
        if not year or pub.get("format", "full") not in ("full", "regular"):
            continue
        venue = VENUE_ALIASES.get(venue, venue)
        if venue == "NeurIPS Datasets and Benchmarks" and year >= 2022:
            venue = "NeurIPS"
        if venue in CCF_A_VENUES:
            years[year].append((venue, r))
    return years


def ccf_a_index(years, related, root):
    ordered = sorted(years, reverse=True)
    lines = ['<a id="top"></a>', "", "# CCF A 类论文 · CCF A Papers", "",
             f"[首页](../README.zh-CN.md#library) · [全部论文](papers.md) · 共 {sum(map(len, years.values()))} 篇", "",
             " · ".join(f"[{year}](#year-{year})" for year in ordered), "",
             f"各年份均按 [CCF 第七版目录（2026 年）]({CCF_DIRECTORY}) 筛选 A 类会议长文。"
             "同一年内按会议和标题排序。", "",
             "本页将 PVLDB 和 PACMMOD（SIGMOD）分别归入 VLDB 和 SIGMOD，"
             "并收录自 2022 年起进入 [NeurIPS 主论文集](https://proceedings.neurips.cc/) 的数据集与评测长文。", ""]
    for year in ordered:
        lines += [f'<a id="year-{year}"></a>', "", f"## {year}", ""]
        for _, r in sorted(years[year], key=lambda item: (item[0], item[1]["title"].casefold())):
            lines += [f'<a id="{r["id"].lower()}"></a>', ""]
            lines += paper_card(r, extra=topic_links(r, "topics/", public=True),
                                preview_dir=root / "assets" / "papers")
            if related[r["id"]]:
                lines += [" · ".join(related[r["id"]]), ""]
            lines += ["---", ""]
        lines += ["[↑ 返回年份导航](#top)", ""]
    return lines


def build(root=ROOT):
    entries = load_catalog(root)
    docs = root / "docs"
    groups = {kind: [r for r in entries.values() if r["type"] == kind] for kind in TYPES}
    ccf_years = ccf_a_groups(groups["paper"])
    ccf_a_ids = {r["id"] for group in ccf_years.values() for _, r in group}
    navigation(entries.values(), docs, ccf_a_ids=ccf_a_ids)

    related = defaultdict(list)
    papers = {}
    for r in entries.values():
        for rel in r.get("relations", []):
            target = entries[rel["target"]]
            related[r["id"]].append(RELATIONS[rel["type"]] + " " + link(target))
            if rel["type"] in ("introduces_benchmark", "has_official_implementation") and target["id"] not in papers:
                papers[target["id"]] = r
            else:
                related[target["id"]].append(TYPES[r["type"]] + " " + link(r))

    guides = {"report": "Reports", "project": "Projects", "benchmark": "Benchmarks"}
    for kind, records in groups.items():
        if kind in guides:
            lines = ['<a id="top"></a>', "", f"# {TYPES[kind]} · {guides[kind]}", "",
                     f"[首页](../README.md) · [系统案例](systems.md) · 共 {len(records)} 条", ""]
        else:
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
                topics = topic_links(r, "topics/", public=True)
                if kind == "paper":
                    lines += paper_card(r, extra=topics, preview_dir=root / "assets" / "papers",
                                        ccf_a=rid in ccf_a_ids)
                elif kind in guides:
                    lines += resource_card(r, root / "assets", topics, papers.get(rid))
                else:
                    lines += [f"**[{r['title']}]({r['source']})**", ""] + summary_lines(r)
                    refs = f"[原文]({r['source']})"
                    if "source_zh" in r:
                        refs += f" · [中文原文]({r['source_zh']})"
                    lines += [f"{refs}{figure_link(r)} · {rid}", ""]
                if related[rid]:
                    lines += [" · ".join(related[rid]), ""]
                if kind == "resource":
                    meta = f"核读 {r['checked_at']} · {BASIS[r['content_basis']]}"
                    lines += [" · ".join(filter(None, [topics, meta])), ""]
                lines += ["---", ""]
            if kind in guides:
                lines += ["[↑ 返回页首](#top)", ""]
        write(docs / f"{kind}s.md", lines)

    write(docs / "ccf-a.md", ccf_a_index(ccf_years, related, root))
    write(root / "README.md", homepage(entries, zh=False))
    write(root / "README.zh-CN.md", homepage(entries, zh=True))


def check_links(root=ROOT):
    pages = [root / "README.md", root / "README.zh-CN.md", root / "CONTRIBUTING.md",
             *(root / "docs").rglob("*.md")]
    anchors = {}
    for page in pages:
        text = page.read_text(encoding="utf-8")
        ids = re.findall(r'<a id="([^"]+)">', text)
        if len(ids) != len(set(ids)):
            raise ValueError(f"{page} 存在重复锚点")
        anchors[page] = set(ids) | set(re.findall(r"^#+ (.+)$", text, re.M))
    for page in pages:
        text = page.read_text(encoding="utf-8")
        for link in re.findall(r"\]\(([^)]+)\)", text) + re.findall(r'<img src="([^"]+)"', text):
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
