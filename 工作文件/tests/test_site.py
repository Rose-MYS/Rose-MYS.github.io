"""Build contract tests. No writes to the checkout or external requests."""

import hashlib
import sys
import unittest
from unittest.mock import patch
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "工作文件"), str(ROOT / "工作文件" / "generator")]

from build import build_site
from open_source import caption, load_snapshot, map_data, merged
from content.contributions import TEAM
from sync_github import Calendar, activity, refresh
from projects import load_projects
from writing import load_articles


class SiteTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.files = build_site()
        cls.pages = {path: data for path, data in cls.files.items() if path.endswith(".html")}

    def test_committed_outputs_match(self):
        for path, content in self.files.items():
            with self.subTest(path=path):
                self.assertTrue((ROOT / path).read_text("utf-8") == content, f"{path} needs rebuilding")

    def test_navigation_and_asset_versions_are_shared(self):
        for path, page in self.pages.items():
            with self.subTest(path=path):
                for asset in ["assets/site.js", "assets/style.css"]:
                    digest = hashlib.sha256(self.files[asset].encode()).hexdigest()[:12]
                    self.assertIn(f'{asset}?v={digest}"', page)
                nav = page.split('<nav class="nav">')[1].split('</nav>')[0]
                self.assertEqual(nav.count('aria-current="page"'), 1)
                for name in ("Home", "About", "Projects", "Open source", "Writing"):
                    self.assertIn(f">{name}<", nav)
                self.assertEqual(page.count("data-goatcounter="), 1)

    def test_public_urls_and_metadata(self):
        self.assertTrue((ROOT / "assets/rose-card.png").is_file())
        covers = {f'writing/{a["slug"]}/index.html': a['cover']
                  for a in load_articles() if a.get("cover")}
        sitemap = ElementTree.fromstring(self.files["sitemap.xml"])
        urls = [loc.text for loc in sitemap.findall("{*}url/{*}loc")]
        self.assertEqual(len(urls), len(set(urls)))
        for path, page in self.pages.items():
            url = "https://rose-mys.github.io/" + path.removesuffix("index.html")
            with self.subTest(path=path):
                self.assertIn(url, urls)
                self.assertIn(f'<link rel="canonical" href="{url}">', page)
                self.assertIn(f'<meta property="og:url" content="{url}">', page)
                image = covers.get(path, "assets/rose-card.png")
                self.assertIn(f'property="og:image" content="https://rose-mys.github.io/{image}"', page)
                self.assertIn(f'property="og:image:height" content="{675 if path in covers else 630}"', page)
        self.assertIn("https://rose-mys.github.io/projects/shapesound/play/", urls)
        self.assertNotIn("projects/shapesound/play/index.html", self.files)

    def test_projects_can_outgrow_star_chart(self):
        projects = load_projects()
        for n in range(len(projects), max(21, len(projects) + 1)):
            projects.append(dict(projects[0], slug=f"new-{n}", order=1000+n, featured=None))
        files = build_site(projects=projects)
        self.assertIn(f"all {len(projects)} projects", files["index.html"])
        self.assertIn(f'projects/{projects[-1]["slug"]}/', files["projects/index.html"])
        self.assertIn(f'projects/{projects[-1]["slug"]}/index.html', files)

    def test_new_article_appears_first_and_has_its_own_page(self):
        articles = load_articles()
        articles.append(dict(articles[0], slug="new-article", date="2099-01-01"))
        files = build_site(articles=articles)
        listing = files["writing/index.html"]
        self.assertLess(listing.index('href="new-article/"'), listing.index('href="modules-and-big-picture/"'))
        self.assertIn("writing/new-article/index.html", files)

    def test_writing_covers_are_unique_and_only_loaded_in_the_list(self):
        articles = load_articles()
        covers = [a["cover"] for a in articles]
        self.assertEqual(len(set(covers)), len(articles))
        self.assertNotIn('class="post-cover"', self.pages["index.html"])
        for article in articles:
            path = article["cover"]
            self.assertTrue((ROOT / path).read_bytes().startswith(b"\xff\xd8\xff"))
            self.assertEqual(self.pages["writing/index.html"].count(f'src="../{path}"'), 1)
            self.assertNotIn('class="post-cover"', self.pages[f'writing/{article["slug"]}/index.html'])

    def test_duplicate_slugs_fail_before_writing(self):
        projects = load_projects()
        with self.assertRaisesRegex(ValueError, "shapesound"):
            build_site(projects=projects + [projects[0]])

    def test_bad_local_link_is_reported(self):
        articles = load_articles()
        articles[0]["body"] += '<a href="../../missing/">missing</a>'
        with self.assertRaisesRegex(ValueError, "missing/"):
            build_site(articles=articles)

    def test_current_public_features(self):
        self.assertIn('id="open-source"', self.pages["projects/index.html"])
        self.assertIn('id="work"', self.pages["index.html"])
        self.assertIn('Salamander Grand Piano', self.pages["about/index.html"])
        self.assertIn('src="play/"', self.pages["projects/shapesound/index.html"])
        for slug in ["prompt-emotion", "united-seu"]:
            self.assertNotIn(">GitHub <i>", self.pages[f"projects/{slug}/index.html"])

    def test_public_snapshot_and_map(self):
        data = load_snapshot()
        rows = data["records"]
        self.assertEqual(len({(r["repo"], r["number"]) for r in rows}), len(rows))
        self.assertTrue(all(not r["repo"].lower().startswith("rose-mys/") for r in rows))
        self.assertTrue(all(set(r) == {"number", "repo", "date", "title", "state", "kind"} for r in rows))
        self.assertEqual(self.pages["open-source/index.html"].count('<li data-group='), len(rows))
        self.assertEqual(self.pages["open-source/index.html"].count('class="day lv'), 365)
        self.assertEqual(self.pages["index.html"].count('class="day lv'), 90)
        community = merged(r for r in rows if r["repo"] not in TEAM)
        self.assertIn(f"<dd>{community}</dd>", self.pages["open-source/index.html"])
        sky = map_data(data)
        for a, b in sky["edges"]:
            self.assertTrue(0 <= a < b < len(sky["stars"]))
        for star in sky["stars"]:
            if star["slug"] == "huanfeng/WindInput":
                self.assertEqual(star["href"], "open-source/#windinput")
            else:
                self.assertTrue(star["href"].endswith("#timeline"))
            self.assertIn(star["slug"], {r["repo"] for r in rows})

    def test_windinput_both_repos_share_one_star_and_case(self):
        stars = map_data(load_snapshot())["stars"]
        wind = [s for s in stars if s["slug"].startswith("huanfeng/") and s["slug"].split("/")[-1] in ("WindInput", "wind-setting")]
        self.assertEqual(len(wind), 1)
        self.assertEqual(wind[0]["star_zh"], "清风输入法")
        case = self.pages["open-source/index.html"].split('id="windinput"', 1)[1].split("</article>", 1)[0]
        for link in ("huanfeng/WindInput/pull/503", "huanfeng/wind-setting/pull/5", "../writing/windinput-review/"):
            self.assertIn(link, case)

    def test_external_titles_are_plain_text(self):
        label = caption(dict(repo="example/demo", number=1, title='<img src=x onerror="test">'))
        self.assertNotIn("<", label)
        self.assertIn("&lt;img", label)

    def test_featured_covers_follow_the_content_order(self):
        from projects import illustration
        featured = sorted((p for p in load_projects() if p.get("featured") is not None),
                          key=lambda p: p["featured"])
        home = self.pages["index.html"]
        self.assertEqual(home.count('class="fslide-art"'), len(featured))
        self.assertIn("gesture-conductor", [p["slug"] for p in featured])
        positions = []
        for project in featured:
            path = f'projects/{project["slug"]}/'
            positions.append(home.index(f'class="fslide-art" href="{path}"'))
            drawing = illustration(project)
            for url in ["index.html", "projects/index.html", path + "index.html"]:
                self.assertIn(drawing, self.pages[url])
        self.assertEqual(positions, sorted(positions))

    def test_incomplete_results_leave_snapshot_untouched(self):
        with patch("sync_github.read", return_value='{"incomplete_results":true}'):
            with self.assertRaises(ValueError):
                activity()
        with self.assertRaises(ValueError):
            Calendar().year()
        with patch("sync_github.collect", side_effect=ValueError("offline")):
            with patch.object(Path, "open") as opened:
                with self.assertRaises(ValueError):
                    refresh()
                opened.assert_not_called()
