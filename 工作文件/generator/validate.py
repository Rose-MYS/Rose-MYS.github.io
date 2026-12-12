"""Check content and public links before the first output file is written."""

from datetime import date
from html.parser import HTMLParser
import re
from urllib.parse import unquote, urljoin, urlsplit

from content.constellations import SKY, EDGES, POINTER
from layout import ROOT


def check_records(records, required, bilingual):
    seen = set()
    for row in records:
        slug = row["slug"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or slug in seen:
            raise ValueError(f"Invalid or duplicate slug: {slug}")
        seen.add(slug)
        absent = set(required) - row.keys()
        if absent:
            raise ValueError(f"{slug}: missing {sorted(absent)}")
        date.fromisoformat(row["date"])
        for key in bilingual:
            pair = row[key]
            if not isinstance(pair, (list, tuple)) or len(pair) != 2 or not all(pair):
                raise ValueError(f"{slug}: {key} needs Chinese and English values")
    return seen


def check_content(projects, articles):
    pairs = ["name", "cat", "status", "desc", "tt", "short"]
    slugs = check_records(projects, pairs + [
        "date", "order", "play", "repo", "accent", "facts", "sections"
    ], pairs)
    check_records(articles, ["date", "title", "summary", "category", "body"],
                  ["title", "summary", "category"])
    for project in projects:
        if project.get("demo") and not project["play"]:
            raise ValueError(f"{project['slug']}: demo needs a play URL")
    for key in ("order", "featured"):
        values = [p[key] for p in projects if p.get(key) is not None]
        if len(set(values)) != len(values):
            raise ValueError(f"Project {key} values must be unique")
    if not any(p.get("featured") is not None for p in projects):
        raise ValueError("Select at least one featured project")
    for slug, *_, x, y in SKY:
        if slug not in (None, "about") and slug not in slugs:
            raise ValueError(f"Unknown star project: {slug}")
        if not (0 <= x <= 1 and 0 <= y <= 1):
            raise ValueError(f"Star outside chart: {slug}")
    for a, b in EDGES + POINTER:
        if not (0 <= a < len(SKY) and 0 <= b < len(SKY)):
            raise ValueError(f"Invalid star edge: {a}, {b}")


class References(HTMLParser):
    def __init__(self, path, data):
        super().__init__()
        self.path = path
        self.ids = set()
        self.links = []
        self.feed(data)
        self.close()

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if "id" in values:
            ident = values["id"]
            if ident in self.ids:
                raise ValueError(f"{self.path}: duplicate id {ident}")
            self.ids.add(ident)
        if tag in ("a", "link", "script", "img", "iframe"):
            for key in ("href", "src"):
                if key in values:
                    self.links.append(values[key])


def check_links(files):
    pages = {path: References(path, data) for path, data in files.items() if path.endswith(".html")}
    for source, page in pages.items():
        for link in page.links:
            url = urlsplit(link)
            if url.scheme or url.netloc:
                continue
            path = unquote(urljoin("/" + source, url.path)).lstrip("/")
            if not path or path.endswith("/"):
                path += "index.html"
            # A stale generated page on disk must not hide a missing build input.
            if path not in files:
                local = (ROOT / path).resolve()
                if (not local.is_relative_to(ROOT) or not local.is_file()
                        or (path.endswith(".html") and path != "projects/shapesound/play/index.html")):
                    raise ValueError(f"{source}: broken link {link}")
            if url.fragment and path in pages and unquote(url.fragment) not in pages[path].ids:
                raise ValueError(f"{source}: missing fragment {link}")
