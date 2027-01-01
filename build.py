#!/usr/bin/env python3
"""projects.rec + template.html -> index.html"""
from html import escape
from pathlib import Path

HERE = Path(__file__).parent
REQUIRED = ("Name", "Blurb", "Image", "Alt", "Repo", "Made")


def read_records(text):
    records = []
    for block in text.split("\n\n"):
        lines = [l for l in block.splitlines() if l and not l.startswith(("#", "%"))]
        if lines:
            records.append(dict(l.split(": ", 1) for l in lines))
    return records


def check(p):
    missing = [f for f in REQUIRED if f not in p]
    if missing:
        raise SystemExit(f"{p.get('Name', p)}: missing {', '.join(missing)}")
    if not (HERE / "img" / p["Image"]).exists():
        raise SystemExit(f"{p['Name']}: no such image img/{p['Image']}")


def card(p):
    p = {k: escape(v) for k, v in p.items()}
    main = p.get("Site", p["Repo"])
    tags = "".join(f"<span>{p[f]}</span>" for f in ("Made", "Status") if f in p)
    builds = f'<p class="builds">Builds on {p["Builds_on"]}</p>' if "Builds_on" in p else ""
    source = f'<a class="source" href="{p["Repo"]}" aria-label="{p["Name"]} source code">Source</a>' if "Site" in p else ""
    return f"""<li>
<img src="img/{p['Image']}" alt="{p['Alt']}" width="960" height="720" loading="lazy">
<h2><a class="main" href="{main}">{p['Name']}</a></h2>
<p class="tags">{tags}</p>
<p>{p['Blurb']}</p>
{builds}{source}
</li>"""


projects = read_records((HERE / "projects.rec").read_text())
for p in projects:
    check(p)
page = (HERE / "template.html").read_text().replace("{{cards}}", "\n".join(map(card, projects)))
(HERE / "index.html").write_text(page)
print(f"index.html: {len(projects)} projects")
