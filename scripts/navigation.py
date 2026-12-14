"""Navigation shared by the local inbox and the standalone public catalog."""
from pathlib import Path
from urllib.parse import quote, urlsplit
import yaml

CONFIG = Path(__file__).resolve().parents[1] / "config" / "taxonomy.yaml"
taxonomy = yaml.safe_load(CONFIG.read_text(encoding="utf-8"))
TOPICS = taxonomy["topics"]
TASKS = taxonomy["tasks"]
SHORT_TOPICS = {"understanding": "数据理解", "query-generation": "查询生成",
                "agentic-analytics": "执行与分析", "reliability": "可信、安全与评测"}
TAGS = {tag: key for key, topic in TOPICS.items() for tag in topic["tags"]}
if len(TAGS) != sum(len(t["tags"]) for t in TOPICS.values()):
    raise ValueError("每个导航标签只能属于一个主题")


def validate_browse(record):
    rid = record["id"]
    b = record.get("browse", {})
    if not isinstance(b, dict) or b.keys() - {"tasks", "topics", "tags", "system", "guide"}:
        raise ValueError(f"{rid} 浏览字段错误")
    topics = b.get("topics", {})
    if not isinstance(topics, dict) or topics.keys() - {"primary", "secondary"}:
        raise ValueError(f"{rid} 主题结构错误")
    primary = topics.get("primary")
    secondary = topics.get("secondary", [])
    tags = b.get("tags", [])
    for values, allowed in [(b.get("tasks", []), TASKS), (secondary, TOPICS), (tags, TAGS)]:
        if (not isinstance(values, list) or any(not isinstance(v, str) or v not in allowed for v in values)
                or len(values) != len(set(values))):
            raise ValueError(f"{rid} 无效或重复的导航值 {values}")
    if primary is not None and (not isinstance(primary, str) or primary not in TOPICS or primary in secondary):
        raise ValueError(f"{rid} 主主题无效或与辅助主题重复")
    selected = set(secondary)
    if primary:
        selected.add(primary)
    if selected != {TAGS[tag] for tag in tags}:
        raise ValueError(f"{rid} 主题与子主题标签不对应")
    if not isinstance(b.get("guide", False), bool) or ("system" in b and
            (not isinstance(b["system"], str) or not b["system"].strip())):
        raise ValueError(f"{rid} 入门或系统字段错误")


def validate_figure(record, inbox=None, library=None):
    if "figure_url" not in record:
        return
    value = record["figure_url"]
    error = ValueError(f"{record['id']} 的 figure_url 无效或图片缺失")
    if not isinstance(value, str) or not value.strip() or value != value.strip() or "\\" in value:
        raise error
    url = urlsplit(value)
    if url.scheme == "https" and url.hostname and url.username is None and url.path.strip("/"):
        if any(c.isspace() for c in value):
            raise error
        return
    if inbox is None or url.scheme or url.netloc or Path(value).is_absolute() or url.query or url.fragment:
        raise error
    path = (inbox / value).resolve()
    if not (path.is_relative_to(inbox) or (library and path.is_relative_to(library))):
        raise error
    if not path.is_file() or path.suffix.lower() not in {".png", ".jpg", ".jpeg", ".webp", ".gif", ".svg"}:
        raise error


def figure_link(record, up="", *, embed=False):
    if not embed and (source := record.get("figure_source")):
        page = urlsplit(source).fragment.removeprefix("page=")
        label = f"图示 · PDF 第 {page} 页" if page.isdigit() else "原图"
        return f" · [{label}]({source})"
    value = record.get("figure_url")
    if not value:
        return ""
    dest = quote(value, safe=":/?&=%+#@,;~") if urlsplit(value).scheme else quote(up + value)
    label = "配图" if record["type"] == "paper" else "核心图"
    return f"![{record['id']} 核心图]({dest})" if embed else f" · [{label}]({dest})"


def validate_paper(record):
    pub = record.get("publication", {})
    if not isinstance(pub, dict):
        raise ValueError(f"{record['id']} 出版信息格式错误")
    for key in ("year", "conference_year"):
        if key in pub and not (isinstance(pub[key], int) and 1000 <= pub[key] <= 9999):
            raise ValueError(f"{record['id']} 年份应为四位整数")
    if "venue" in pub and not isinstance(pub["venue"], str):
        raise ValueError(f"{record['id']} 会议或期刊名应为文本")
    if "code_url" in record:
        value = record["code_url"]
        url = urlsplit(value) if isinstance(value, str) else None
        if not url or url.scheme != "https" or not url.hostname or any(c.isspace() for c in value):
            raise ValueError(f"{record['id']} 官方代码需要 HTTPS 链接")


def publication_label(r):
    pub = r.get("publication", {})
    venue = pub.get("venue", "")
    year = pub.get("year") or r.get("first_public", "")
    if venue == "PACMMOD (SIGMOD)" and year and pub.get("conference_year"):
        return f"PACMMOD {year} · SIGMOD {pub['conference_year']}"
    return " ".join(str(v) for v in (venue, year) if v)


def ccf_a_badge(r, up):
    return (f' [<img src="{up}../assets/icons/ccf-a.svg" width="48" height="18" '
            f'align="absmiddle" alt="CCF A">]({up}ccf-a.md#{r["id"].lower()})')


def paper_card(r, up="", extra="", preview_dir=None, title_url=None, *, ccf_a=False):
    info = publication_label(r)
    if title_url and info:
        info = f"**{info}**"
    if ccf_a:
        info += ccf_a_badge(r, up)
    meta = (info + " · " if info else "") + "Paper"
    if r.get("abstract") and r.get("content_basis") in {"workbook", "prior_notes"}:
        meta += " · 摘要待核"
    elif r.get("content_basis") == "abstract":
        meta += " · 仅核对原摘要"
    paper_label = f"![]({up}../assets/icons/file.svg) 论文原文" if preview_dir else "论文原文"
    links = f"[{paper_label}]({r['source']})"
    if r.get("code_url"):
        code_label = "官方代码"
        if preview_dir and urlsplit(r["code_url"]).hostname == "github.com":
            code_label = f"![]({up}../assets/icons/github.svg) " + code_label
        links += f" · [{code_label}]({r['code_url']})"
    lines = [f"**[{r['title']}]({title_url or r['source']})**", "", meta, "",
             r.get("abstract") or "摘要待补", ""]
    previews = list(preview_dir.glob(f"{r['id']}_fig*.png")) if preview_dir else []
    if previews:
        if len(previews) != 1 or r.get("figure_url"):
            raise ValueError(f"{r['id']} 只能展示一张论文配图")
        preview = previews[0]
        number = preview.stem.split("_fig")[-1]
        if not number.isdigit() or preview.is_symlink() or preview.read_bytes()[:8] != b"\x89PNG\r\n\x1a\n":
            raise ValueError(f"{preview.name} 需要按论文编号和图号命名的 PNG")
        alt = f"{r['title']} · 图 {number}"
        image = f"![{alt}]({up}../assets/papers/{preview.name})"
        source = r.get("figure_source", r["source"])
        lines += [f"[{image}]({source})", ""]
    else:
        links += figure_link(r, up)
    if extra:
        links += " · " + extra
    if image := figure_link(r, up, embed=True):
        lines += [image, ""]
    if preview_dir and (note := r.get("figure_note")):
        lines += [f"> **读图**　{note}", ""]
    lines += [links, ""]
    return lines


def summary_lines(record, up=""):
    lines = [record.get("summary", "待补简介"), ""]
    if image := figure_link(record, up, embed=True):
        lines += [image, ""]
    return lines


def resource_card(r, assets, extra, paper=None, up="", title_url=None, *, ccf_a=False):
    kind = r["type"]
    label, link = {"project": ("项目", "项目仓库"), "report": ("报告", "报告原文"),
                   "benchmark": ("评测", "评测来源"), "resource": ("学习资源", "资源入口")}[kind]
    meta = " · ".join(filter(None, (label, r.get("organization"), r.get("first_public"))))
    preview = None
    if kind in ("report", "project"):
        preview = next((p for p in (assets / f"{kind}s").glob(f"{r['id']}.*")
                        if p.suffix in {".png", ".jpg"}), None)
    if paper:
        relation = "提出论文" if kind == "benchmark" else "配套论文"
        meta += f" · [{relation} · {publication_label(paper)}]({up}papers.md#{paper['id'].lower()})"
        if ccf_a:
            meta += ccf_a_badge(paper, up)
        if kind == "benchmark" and r.get("figure_source") and r["figure_source"] == paper.get("figure_source"):
            preview = next((assets / "papers").glob(f"{paper['id']}_fig*.png"), None)
    lines = [f"**[{r['title']}]({title_url or r['source']})**", "", meta, "", r.get("summary", "待补简介"), ""]
    if preview:
        image = f"![{r['title']} · 核心图]({up}../assets/{preview.relative_to(assets)})"
        source = r.get("figure_source") or r.get("figure_url") or r["source"]
        lines += [f"[{image}]({source})", ""]
    elif image := figure_link(r, up, embed=True):
        lines += [image, ""]
    icon = "github" if urlsplit(r["source"]).hostname == "github.com" else "file"
    links = f"[![]({up}../assets/icons/{icon}.svg) {link}]({r['source']})"
    if r.get("source_zh"):
        links += f" · [中文原文]({r['source_zh']})"
    if not preview and not r.get("figure_url"):
        links += figure_link(r, up)
    if extra:
        links += " · " + extra
    return lines + [links, ""]


def topic_label(key, label, up=""):
    if key not in SHORT_TOPICS:
        return label
    return f'<img src="{up}assets/icons/{key}.svg" width="18" height="18" align="absmiddle" alt=""> {label}'


def topic_links(r, prefix, *, public=False):
    t = r.get("browse", {}).get("topics", {})
    primary = t.get("primary")
    keys = ([primary] if primary else []) + t.get("secondary", [])
    links = []
    for key in keys:
        label = TOPICS[key]["name"]
        if public:
            label = topic_label(key, SHORT_TOPICS.get(key, label), "../")
        links.append(f"[{label}]({prefix}{key}.md)")
    return " · ".join(links)


def navigation(records, docs, local=None, *, ccf_a_ids=()):
    """Write topic and system views and return the Markdown for the home page."""
    public = local is None
    prefix = "docs/" if public else ""
    back = "../../README.md" if public else "../README.md"
    (docs / "topics").mkdir(parents=True, exist_ok=True)
    home = ["## 研究主题", "", "按资料讨论的问题浏览。同一条资料在一个主题内只计一次，跨主题会分别计数。", ""]
    guide = [r for r in records if r.get("browse", {}).get("guide")]
    if guide and not public:
        home[0:0] = ["[综述与学习资源](#领域入门)", ""]
    systems = {}
    for r in records:
        name = r.get("browse", {}).get("system")
        if name:
            systems.setdefault(name, []).append(r)

    assets = docs.parent / "assets"
    linked_papers = {}
    if public:
        for paper in records:
            if paper["type"] == "paper":
                for rel in paper.get("relations", []):
                    if rel["type"] in ("introduces_benchmark", "has_official_implementation"):
                        linked_papers.setdefault(rel["target"], paper)

    def card(r, role="", system=False):
        rid = r["id"]
        up = "" if system else "../"
        dest = f"{up}{r['type']}s.md#{rid.lower()}" if public else r["source"]
        if public:
            kind = r["type"]
            if kind == "paper":
                return paper_card(r, up, role, assets / "papers", dest, ccf_a=not system and rid in ccf_a_ids)
            paper = linked_papers.get(rid) if system or kind == "benchmark" else None
            return resource_card(r, assets, role, paper, up, dest,
                                 ccf_a=not system and paper is not None and paper["id"] in ccf_a_ids)
        local_ref = local[rid].replace("](", f"]({up}")
        if r["type"] == "paper":
            ref = rid + " · " + local_ref
            return paper_card(r, up, " · ".join(v for v in (ref, role) if v))
        labels = [role, r["type"], r.get("content_basis", "待核"), local_ref]
        return [f"**[{rid} · {r['title']}]({dest})**", "",
                " · ".join(v for v in labels if v), ""] + summary_lines(r, up)

    for area, heading in [("core", ""), ("related", "## 扩展领域")]:
        if heading:
            home.extend([heading, ""])
        home += ["| 主题 | 研究问题 | 主主题 | 关联 |", "|---|---|---:|---:|"]
        for key, topic in TOPICS.items():
            if topic.get("area", "core") != area:
                continue
            groups = {tag: [] for tag in topic["tags"]}
            refs = {tag: [] for tag in groups}
            main = extra = 0
            for r in records:
                b = r.get("browse", {})
                tags = [v for v in b.get("tags", []) if v in groups]
                if tags:
                    primary = b["topics"].get("primary") == key
                    main += primary
                    extra += not primary
                    groups[tags[0]].append((not primary, r))
                    for tag in tags[1:]:
                        refs[tag].append(r)
            home.append(f"| [{topic['name']}]({prefix}topics/{key}.md) · {topic['en']} | {topic['question']} | {main} | {extra} |")
            if public:
                page = ['<a id="top"></a>', "", f"# {topic_label(key, topic['name'], '../../')} · {topic['en']}", "",
                        f"[返回目录]({back}) · 共 {main + extra} 条 · 主主题 {main} 条 · 关联 {extra} 条", "",
                        f"> **{topic['question']}**", ">", f"> {topic['boundary']}", ""]
            else:
                page = [f"# {topic['name']} · {topic['en']}", "",
                        f"[返回目录]({back}) · 主主题 {main} 条 · 关联 {extra} 条", "",
                        topic["question"], "", topic["boundary"], ""]
                page += ["候选初分，未正式收录。workbook 表示原表简介，prior_notes 表示前期笔记。", ""]
            page += [" · ".join(f"[{topic['tags'][tag]['name']} ({len(group) + len(refs[tag])})](#{tag})"
                              for tag, group in groups.items() if group or refs[tag]) or "暂无条目。", ""]
            for tag, group in groups.items():
                if not group and not refs[tag]:
                    continue
                info = topic["tags"][tag]
                page += [f'<a id="{tag}"></a>', "", f"## {info['name']} · {info['en']}", "", info["question"], ""]
                if refs[tag] and not public:
                    page += ["同页参见　" + " · ".join(f"[{r['id']}](#item-{r['id'].lower()})" for r in refs[tag]), ""]
                for index, (secondary, r) in enumerate(sorted(group, key=lambda pair: pair[0])):
                    tags = [t for t in r["browse"]["tags"] if t in groups]
                    role = "关联" if secondary else "主主题"
                    if public and index:
                        page += ["---", ""]
                    page += [f'<a id="item-{r["id"].lower()}"></a>', ""]
                    if public:
                        names = " · ".join(f"[{topic['tags'][t]['name']}](#{t})" for t in tags)
                    else:
                        names = "、".join(topic["tags"][t]["name"] for t in tags)
                    page += card(r, role + " · " + names)
                if public:
                    if refs[tag]:
                        page += ["**同页相关资料**", ""]
                        for r in refs[tag]:
                            label = publication_label(r) if r["type"] == "paper" else r.get("organization")
                            suffix = f" · {label}" if label else ""
                            if r["id"] in ccf_a_ids:
                                suffix += ccf_a_badge(r, "../")
                            page.append(f"- [{r['title']}](#item-{r['id'].lower()}){suffix}")
                        page.append("")
                    page += ["[↑ 返回主题导航](#top)", ""]
            (docs / "topics" / f"{key}.md").write_text("\n".join(page).rstrip() + "\n")
        home.append("")

    ordered = sorted(systems.items(), key=lambda pair: pair[0].casefold())
    total = sum(map(len, systems.values()))
    if public:
        kinds = {"paper": "论文", "report": "报告", "project": "项目", "benchmark": "评测", "resource": "资源"}
        page = ['<a id="top"></a>', "", "# 系统与工业实践 · Systems & Industry Case Studies", "",
                f"[首页](../README.md) · {len(systems)} 个系统与案例 · {total} 条资料", "",
                "**案例选读**　[Uber 如何确认候选表](#sys-i24) · [WrenAI 如何将指标转成 SQL](#sys-o02) · "
                "[DoorDash 如何核验指标口径](#sys-i15)", "",
                "<details>", "<summary>按名称查找系统与案例（A–Z）</summary>", "",
                "| 系统与案例 | 类型 | 一句话简介 |", "| --- | --- | --- |"]
        for name, group in ordered:
            for r in group:
                brief = r["brief_zh"].replace("|", r"\|")
                page.append(f"| [{name}](#sys-{r['id'].lower()}) | {kinds[r['type']]} | {brief} |")
        page += ["", "</details>", ""]
    else:
        page = ["# 系统与工业实践", "", "[返回目录](README.md)", "",
                "按系统、工具或工程案例归集资料。各条说明以对应来源为限，未列出的能力仍需核实。", ""]
    for name, group in ordered:
        for index, r in enumerate(group):
            if public:
                if index:
                    page += ["---", ""]
                page += [f'<a id="sys-{r["id"].lower()}"></a>', ""]
            lines = card(r, topic_links(r, "topics/", public=public), system=True)
            if public and len(group) == 1 and name == r["title"]:
                lines[0] = "## " + lines[0]
            elif not index:
                page += [f"## {name}", ""]
            page += lines
        if public:
            page += ["[↑ 返回系统目录](#top)", ""]
    if not systems:
        page.append("暂无条目。")
    (docs / "systems.md").write_text("\n".join(page).rstrip() + "\n")
    home += [f"[系统与工业实践]({prefix}systems.md) · {total} 条资料", ""]
    if guide:
        home += ["## 领域入门", ""]
        for r in guide:
            dest = f"docs/{r['type']}s.md#{r['id'].lower()}" if public else r["source"]
            home.append(f"- [{r['title']}]({dest})")
        home.append("")
    return home
