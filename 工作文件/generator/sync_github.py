"""Refresh the static snapshot from the same public pages a signed-out reader sees."""
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta, timezone
from html.parser import HTMLParser
import json
import re
from time import sleep
from urllib.parse import urlencode
from urllib.request import Request, urlopen

from layout import CONTENT, GH

USER = GH.rsplit("/", 1)[1]
SNAPSHOT = CONTENT / "github.json"
API = "https://api.github.com"
ZONE = timezone(timedelta(hours=8))


def read(url):
    req = Request(url, headers={"User-Agent": "Rose-public-notebook", "Accept-Language": "en-US"})
    for attempt in range(3):
        try:
            with urlopen(req, timeout=25) as response:
                return response.read().decode("utf-8")
        except OSError:
            if attempt == 2:
                raise
            sleep(2 ** attempt)


def activity():
    records = {}
    query = f"author:{USER} is:public -user:{USER}"
    for page in range(1, 11):
        params = urlencode(dict(q=query, per_page=100, page=page, sort="created", order="desc"))
        result = json.loads(read(f"{API}/search/issues?{params}"))
        if result["incomplete_results"] or not result["items"]:
            raise ValueError("Incomplete GitHub search")
        for item in result["items"]:
            repo = item["repository_url"].removeprefix(API + "/repos/")
            if (not re.fullmatch(r"[\w.-]+/[\w.-]+", repo) or
                    repo.split("/")[0].lower() == USER.lower() or
                    item["user"]["login"].lower() != USER.lower()):
                raise ValueError("Unexpected GitHub author or repository")
            pr = item.get("pull_request")
            merged = pr["merged_at"] if pr else None
            state = "merged" if merged else item["state"]
            when = merged or item["closed_at"] or item["created_at"]
            number = int(item["number"])
            records[repo, number] = dict(repo=repo, number=number, kind="pr" if pr else "issue",
                                         state=state, date=datetime.fromisoformat(when).astimezone(ZONE).date().isoformat(),
                                         title=" ".join(item["title"].split()))
        if len(records) == result["total_count"]:
            return sorted(records.values(), key=lambda r: (r["date"], r["repo"], r["number"]), reverse=True)
    raise ValueError("Truncated GitHub search, keep the previous snapshot")


def repositories():
    stars = {}
    for page in range(1, 101):
        rows = json.loads(read(f"{API}/users/{USER}/repos?type=owner&per_page=100&page={page}"))
        for repo in rows:
            if not repo["fork"] and not repo["private"] and repo["visibility"] == "public":
                stars[repo["name"]] = int(repo["stargazers_count"])
        if len(rows) < 100 and stars:
            return stars
    raise ValueError("Incomplete repository listing")


class Calendar(HTMLParser):
    """Read only the public day cells, never HTML, usernames or commit messages."""
    def __init__(self):
        super().__init__()
        self.cells = {}
        self.target = None
        self.counts = {}

    def handle_starttag(self, tag, attrs):
        attr = dict(attrs)
        if tag == "td" and "data-date" in attr and "data-level" in attr:
            self.cells[attr["id"]] = date.fromisoformat(attr["data-date"])
        if tag == "tool-tip":
            self.target = self.cells.get(attr.get("for"))

    def handle_endtag(self, tag):
        if tag == "tool-tip":
            self.target = None

    def handle_data(self, data):
        if self.target:
            match = re.match(r"(No|[0-9,]+) contributions?\b", data.strip())
            if match:
                value = match[1].replace(",", "")
                self.counts[self.target] = 0 if value == "No" else int(value)

    def year(self):
        if len(self.counts) < 365 or len(self.cells) != len(self.counts):
            raise ValueError(f"GitHub calendar incomplete ({len(self.counts)} days)")
        first = max(self.counts) - timedelta(days=364)
        return dict(start=first.isoformat(), days=[self.counts[first + timedelta(days=i)] for i in range(365)])


def calendar():
    parser = Calendar()
    parser.feed(read(f"https://github.com/users/{USER}/contributions"))
    parser.close()
    return parser.year()


def collect():
    with ThreadPoolExecutor(max_workers=3) as pool:
        records, repos, chart = pool.map(lambda fn: fn(), (activity, repositories, calendar))
    today = datetime.now(ZONE).date()
    if not 363 <= (today - date.fromisoformat(chart["start"])).days <= 366:
        raise ValueError("Stale contribution calendar")
    return dict(updated=today.isoformat(), records=records, repos=repos, calendar=chart)


def refresh(path=SNAPSHOT):
    data = collect()
    content = json.dumps(data, ensure_ascii=False, indent=2) + "\n"
    if not path.exists() or path.read_text("utf-8") != content:
        staging = path.with_suffix(".json.new")
        with staging.open("x", encoding="utf-8", newline="\n") as output:
            output.write(content)
        staging.replace(path)
    print(data["updated"], len(data["records"]), "PRs and issues,", sum(data["calendar"]["days"]), "contributions")


if __name__ == "__main__":
    refresh()
