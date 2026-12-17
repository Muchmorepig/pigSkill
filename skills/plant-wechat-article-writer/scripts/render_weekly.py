"""Render a verified public issue as one portable HTML file. Python 3.9+, offline."""
import argparse
import base64
from collections import Counter
from datetime import date
from html import escape, unescape
import json
from pathlib import Path
from string import Template
from urllib.parse import urlsplit

TEMPLATE = Path(__file__).resolve().parents[1] / "assets" / "weekly-wechat.html"


def clean(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("请填入非空文本")
    return escape(value.strip())


def link(value):
    address = urlsplit(value)
    if (address.scheme != "https" or not address.hostname or address.username is not None
            or any(ch.isspace() for ch in value)):
        raise ValueError("请使用已核实的 HTTPS 网址")
    return clean(value)


def source_list(studies):
    counts = Counter(clean(item["source"]) for item in studies)
    groups = {}
    for name, count in counts.most_common():
        groups.setdefault(count, []).append(name)
    return "，".join(
        "、".join(names) + ("（各 " if len(names) > 1 else "（") + f"{count} 篇）"
        for count, names in groups.items()
    )


def metadata(item):
    info = clean(item["source"])
    kind = item["kind"]
    if kind not in ("论文", "预印本", "工具", "数据集", "评论"):
        raise ValueError("请核实发表类型")
    if kind == "预印本" or (kind != "论文" and item.get("version")):
        info += " " + clean(item["version"])
    info += " · " + date.fromisoformat(item["date"]).isoformat()
    if kind == "预印本":
        info += '<br><strong style="color:#B42318;font-weight:700;">预印本 · 未经同行评议</strong>'
    elif kind != "论文":
        info += " · " + kind
    return info


def screenshot(fig, base):
    if not fig:
        return ""
    path = (base / fig["file"]).resolve()
    if not path.is_relative_to(base) or not path.is_file():
        raise ValueError("截图须位于输入目录内。缺图时请省略 figure 字段")
    data = path.read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n") and data.endswith(b"IEND\xaeB\x60\x82"):
        mime = "image/png"
    elif data.startswith(b"\xff\xd8\xff") and data.rstrip().endswith(b"\xff\xd9"):
        mime = "image/jpeg"
    else:
        raise ValueError("仅接受 PNG 或 JPEG 原图截图")
    payload = base64.b64encode(data).decode("ascii")
    alt = clean(fig["alt"])
    credit = ""
    if fig.get("credit"):
        credit = ('<p style="margin:5px 0 0;font-size:12px;color:#53695F;">'
                  + clean(fig["credit"]) + "</p>")
    return ('<section style="margin:0 0 15px;text-align:center;">'
            f'<img src="data:{mime};base64,{payload}" alt="{alt}" '
            'style="display:block;margin:auto;max-width:100%;height:auto;">'
            + credit + "</section>")


def render(issue, base):
    head, study, tail = map(Template, TEMPLATE.read_text(encoding="utf-8").split("<!-- STUDY -->"))
    items = issue["studies"]
    if not items:
        raise ValueError("未提供文章")
    title = "植物研究周报｜" + clean(issue["topics"])
    parts = [head.substitute(title=title, sources=source_list(items), lead=clean(issue["lead"]))]
    for index, item in enumerate(items, 1):
        paragraphs = item["paragraphs"]
        if not isinstance(paragraphs, list) or not paragraphs:
            raise ValueError(f"第 {index} 篇缺少解读段落")
        explanation = "\n".join(
            '<p style="margin:0 0 13px;font-size:16px;line-height:1.83;letter-spacing:0.25px;">'
            + clean(text) + "</p>" for text in paragraphs
        )
        resources = "".join(
            '<p style="font-size:14px;margin:10px 0 0;overflow-wrap:anywhere;">'
            f'<a style="color:#10573E;" href="{link(res["url"])}">{clean(res["name"])}</a></p>'
            for res in item.get("resources", [])
        )
        parts.append(study.substitute(
            number=f"{index:02d}", topic=clean(item["topic"]), headline=clean(item["headline"]),
            original=clean(item["original"]), url=link(item["url"]), metadata=metadata(item),
            screenshot=screenshot(item.get("figure"), base), finding=clean(item["finding"]),
            explanation=explanation, highlight=clean(item["highlight"]), resources=resources,
        ))
    parts.append(tail.substitute(summary=clean(issue["summary"])))
    output = "".join(parts)
    for phrase in ("研究点评", "局限", "研究启发", "建议重点读", "阅读排名"):
        if phrase in output:
            raise ValueError(f"请检查公开稿用语「{phrase}」")
    return title, output


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("issue", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    content = json.loads(args.issue.read_text(encoding="utf-8"))
    title, result = render(content, args.issue.resolve().parent)
    with args.output.open("x", encoding="utf-8") as file:
        file.write(result)
    print(unescape(title))
