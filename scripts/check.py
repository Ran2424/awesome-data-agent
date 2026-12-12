"""Validate the public catalog without making network requests."""
from pathlib import Path
from datetime import date
from urllib.parse import urlsplit
import re
import yaml
from navigation import validate_browse, validate_figure, validate_paper

ROOT = Path(__file__).resolve().parents[1]
TYPES = {"paper": "学术论文", "report": "报告与文档", "project": "开源项目",
         "benchmark": "数据集与评测", "resource": "学习与检索资源"}
PREFIX = {"paper": "P", "report": "I", "project": "O", "benchmark": "B", "resource": "W"}
FIELDS = set("id type title title_en short_title brief_zh summary_en source content_basis checked_at browse aliases authors "
             "organization first_public publication identifiers license methods relations figure_url figure_source source_zh revision".split())
BASIS = {"abstract", "fulltext", "official_page", "readme", "abstract_and_intro", "paper_sections"}
RELATIONS = {"has_official_implementation", "introduces_benchmark", "evaluated_on",
             "describes_system", "extended_by", "documented_by"}


def load_catalog(root=ROOT):
    entries = {}
    identities = set()
    for kind in TYPES:
        path = root / "data" / f"{kind}s.yaml"
        records = yaml.safe_load(path.read_text(encoding="utf-8"))
        if not isinstance(records, list):
            raise ValueError(f"{path.name} 应为列表，空表写 []")
        description = "abstract" if kind == "paper" else "summary"
        allowed = FIELDS | ({"abstract", "code_url", "figure_note"} if kind == "paper" else {"summary"})
        for r in records:
            for key in ("id", "title", "source", description, "summary_en", "content_basis"):
                if not isinstance(r.get(key), str) or not r[key].strip():
                    raise ValueError(f"{path.name} 缺少 {key}")
            rid = r["id"]
            brief = r.get("brief_zh")
            if (not isinstance(brief, str) or not brief.strip() or len(brief.splitlines()) != 1
                    or re.search(r"[。！？]\s*\S", brief)):
                raise ValueError(f"{rid} 的 brief_zh 需要一句中文首页简介")
            for key in ("title_en", "short_title", "figure_note"):
                if key in r and (not isinstance(r[key], str) or not r[key].strip()):
                    raise ValueError(f"{rid} 的 {key} 应为非空文本")
            if ("figure_note" in r and not r.get("figure_source") and not r.get("figure_url")
                    and not any((root / "assets" / "papers").glob(f"{rid}_fig*.png"))):
                raise ValueError(f"{rid} 图解缺少原图出处")
            if not rid.startswith(PREFIX[kind]):
                raise ValueError(f"{rid} 与 {kind} 的编号前缀不符")
            if r.get("type") != kind or set(r) - allowed or r["content_basis"] not in BASIS:
                raise ValueError(f"{rid} 类别、字段或核读依据错误，请检查私有字段")
            for name in [rid, *r.get("aliases", [])]:
                if not re.fullmatch(r"[A-Z][0-9]{2,}", name) or name in identities:
                    raise ValueError(f"编号错误或重复 {name}")
                identities.add(name)
            date.fromisoformat(str(r.get("checked_at")))
            url = urlsplit(r["source"])
            if url.scheme not in ("https", "http") or not url.hostname:
                raise ValueError(f"{rid} 缺少有效来源")
            for key in ("source_zh", "figure_source"):
                if key not in r:
                    continue
                value = r[key]
                parsed = urlsplit(value)
                if (parsed.scheme != "https" or not parsed.hostname or parsed.username is not None
                        or any(c.isspace() for c in value)):
                    raise ValueError(f"{rid} 的 {key} 需要公开 HTTPS 地址")
            if "figure_url" in r and "figure_source" in r:
                raise ValueError(f"{rid} 只能选择一张图或一个原图出处")
            if "revision" in r and (kind != "project" or url.hostname != "github.com"
                                    or not re.fullmatch("[0-9a-f]{40}", r["revision"])):
                raise ValueError(f"{rid} 的项目版本无效")
            validate_browse(r)
            validate_figure(r)
            if kind == "paper":
                validate_paper(r)
            entries[rid] = r
    for rid, r in entries.items():
        for rel in r.get("relations", []):
            target = rel.get("target")
            if rel.get("type") not in RELATIONS or target not in entries or target == rid:
                raise ValueError(f"{rid} 关联错误 {rel}")
    return entries


if __name__ == "__main__":
    print(f"通过校验，共 {len(load_catalog())} 条正式资料")
