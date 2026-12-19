"""Collect and validate every generated output in memory."""

from hashlib import sha256
from textwrap import indent
from xml.sax.saxutils import escape

from about import about_page
from home import home_page
from open_source import load_snapshot, open_source_page
from layout import GH, ROOT, SITE, render
from projects import detail_page, directory_page, load_projects
from validate import check_content, check_links
from writing import article_page, load_articles, writing_page

JS = ("theme", "animation", "illustrations", "starfield", "audio",
      "star-controls", "constellation", "feature", "article", "activity", "main")
CSS = ("base", "home", "content", "theme", "training", "writing", "responsive", "notebook")


def bundle(ext, names):
    directory = ROOT / "assets" / ext
    parts = []
    for name in names:
        path = directory / f"{name}.{ext}"
        parts.append(f"/* {ext}/{path.name} */\n" + path.read_text("utf-8").rstrip())
    source = "\n\n".join(parts)
    if ext == "js":
        source = "(function () {\n" + indent(source, "  ") + "\n})();"
    return f"/* Generated from assets/{ext}/ by gen.py. */\n{source}\n"


def version(data):
    return sha256(data).hexdigest()[:12]


def sitemap(pages):
    urls = [p.url for p in pages] + [SITE + "projects/shapesound/play/"]
    rows = "".join(f"  <url><loc>{escape(url)}</loc></url>\n" for url in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + rows + "</urlset>\n")


def build_site(projects=None, articles=None):
    if projects is None:
        projects = load_projects()
    if articles is None:
        articles = load_articles()
    check_content(projects, articles)
    snapshot = load_snapshot()
    projects = [dict(p, stars=snapshot["repos"].get((p["repo"] or "").removeprefix(GH + "/")))
                for p in projects]
    pages = [home_page(projects, articles, snapshot), about_page(), directory_page(projects),
             open_source_page(snapshot),
             *(detail_page(p) for p in projects),
             writing_page(articles), *(article_page(a) for a in articles)]
    assets = {"site.js": bundle("js", JS), "style.css": bundle("css", CSS)}
    versions = {name: version(data.encode("utf-8")) for name, data in assets.items()}
    versions["favicon.svg"] = version((ROOT / "assets/favicon.svg").read_bytes())
    files = {f"assets/{name}": data for name, data in assets.items()}
    files.update({p.path: render(p, versions) for p in pages})
    files["sitemap.xml"] = sitemap(pages)
    check_links(files)
    return files
