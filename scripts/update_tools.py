#!/usr/bin/env python3
"""Refresh the tool count, the category table in README.md, and TOOLS.md
from the live, public tool list. Standard library only.

Run:  python scripts/update_tools.py
Exits non-zero and writes nothing if the list cannot be read or is empty.
"""
import json
import re
import sys
import urllib.request
from collections import OrderedDict
from pathlib import Path

LIST_URL = "https://directory.milunir.com/api/v1/tools.json"
SITE = "https://directory.milunir.com"
ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
TOOLS_MD = ROOT / "TOOLS.md"

UPPER = {"pdf", "css", "html", "json", "xml", "csv", "seo", "url", "uuid", "svg", "png",
         "jpg", "jpeg", "webp", "gif", "ascii", "qr", "rgb", "hex", "id", "api", "sql",
         "yaml", "md", "bmi", "utf", "ip"}
SMALL = {"and", "or", "of", "to", "for", "in", "on", "the", "a", "an", "with"}


def nice(slug):
    words = slug.split("-")
    out = []
    for i, w in enumerate(words):
        if w in UPPER:
            out.append(w.upper())
        elif i > 0 and w in SMALL:
            out.append(w)
        else:
            out.append(w[:1].upper() + w[1:])
    return " ".join(out)


def fetch():
    req = urllib.request.Request(LIST_URL, headers={"User-Agent": "tools-directory-readme-updater"})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = json.load(r)
    tools = data.get("tools") or []
    if not tools:
        sys.exit("The tool list is empty; nothing written.")
    return tools


def group(tools):
    cats = OrderedDict()
    for t in tools:
        parts = t["url"].replace(SITE, "").strip("/").split("/")
        cat, sub = parts[0], (parts[1] if len(parts) > 2 else "")
        cats.setdefault(cat, OrderedDict()).setdefault(sub, []).append(t)
    for subs in cats.values():
        for lst in subs.values():
            lst.sort(key=lambda t: t["name"].lower())
    return OrderedDict(sorted(cats.items(), key=lambda kv: (-sum(map(len, kv[1].values())), kv[0])))


def first_sentence(text):
    text = text.strip()
    cut = text.find(". ")
    return (text[: cut + 1] if cut > 0 else text).replace("|", "\\|")


def category_table(cats):
    rows = ["| Category | Tools | A few to try |", "| --- | ---: | --- |"]
    for cat, subs in cats.items():
        all_tools = sorted((t for lst in subs.values() for t in lst), key=lambda t: t["name"].lower())
        sample = ", ".join(f"[{t['name']}]({t['url']})" for t in all_tools[:3])
        rows.append(f"| [{nice(cat)}]({SITE}/{cat}/) | {len(all_tools)} | {sample} |")
    return "\n".join(rows)


def tools_md(cats, total):
    out = [
        "# All tools",
        "",
        f"{total} tools are live today. Every one runs from the [JSON API](README.md#endpoints) "
        f"and the [MCP server](README.md#connect-an-ai-agent-mcp) under its slug.",
        "",
        "This file is refreshed every day from the live tool list. The newest list is always "
        "`GET https://api.tools-directory.workers.dev/v1/tools`.",
        "",
        "## Categories",
        "",
    ]
    for cat, subs in cats.items():
        n = sum(map(len, subs.values()))
        anchor = re.sub(r"[^a-z0-9 -]", "", nice(cat).lower()).replace(" ", "-")
        out.append(f"- [{nice(cat)}](#{anchor}) ({n})")
    for cat, subs in cats.items():
        out += ["", f"## {nice(cat)}", "", f"[Open the {nice(cat)} page]({SITE}/{cat}/)"]
        for sub, lst in subs.items():
            if sub:
                out += ["", f"### {nice(sub)}"]
            out += ["", "| Tool | Slug | What it does |", "| --- | --- | --- |"]
            out += [f"| [{t['name']}]({t['url']}) | `{t['slug']}` | {first_sentence(t['description'])} |" for t in lst]
    return "\n".join(out) + "\n"


def replace_between(text, name, body):
    pat = re.compile(rf"(<!-- {name}:start -->\n).*?(\n<!-- {name}:end -->)", re.S)
    if not pat.search(text):
        sys.exit(f"README.md is missing the {name} markers; nothing written.")
    return pat.sub(lambda m: m.group(1) + body + m.group(2), text)


def main():
    tools = fetch()
    total = len(tools)
    cats = group(tools)
    readme = README.read_text(encoding="utf-8")
    new = re.sub(r"badge/tools-\d+%20live-", f"badge/tools-{total}%20live-", readme)
    new = replace_between(new, "tool-count", f"**{total} tools** are live today, in {len(cats)} "
                          f"{'category' if len(cats) == 1 else 'categories'}, with new ones added every day.")
    new = replace_between(new, "tool-table", category_table(cats))
    changed = []
    if new != readme:
        README.write_text(new, encoding="utf-8", newline="\n")
        changed.append("README.md")
    md = tools_md(cats, total)
    if not TOOLS_MD.exists() or TOOLS_MD.read_text(encoding="utf-8") != md:
        TOOLS_MD.write_text(md, encoding="utf-8", newline="\n")
        changed.append("TOOLS.md")
    print(f"{total} tools in {len(cats)} categories; changed: {', '.join(changed) or 'nothing'}")


if __name__ == "__main__":
    main()
