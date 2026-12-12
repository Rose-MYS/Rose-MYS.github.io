"""Build contract tests. No writes to the checkout or external requests."""

import hashlib
import sys
import unittest
from pathlib import Path
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[2]
sys.path[:0] = [str(ROOT / "工作文件"), str(ROOT / "工作文件" / "generator")]

from build import build_site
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
                for name in ("Home", "About", "Projects", "Writing"):
                    self.assertIn(f">{name}<", nav)
                self.assertEqual(page.count("data-goatcounter="), 1)

    def test_public_urls_and_metadata(self):
        self.assertTrue((ROOT / "assets/rose-card.png").is_file())
        sitemap = ElementTree.fromstring(self.files["sitemap.xml"])
        urls = [loc.text for loc in sitemap.findall("{*}url/{*}loc")]
        self.assertEqual(len(urls), len(set(urls)))
        for path, page in self.pages.items():
            url = "https://rose-mys.github.io/" + path.removesuffix("index.html")
            with self.subTest(path=path):
                self.assertIn(url, urls)
                self.assertIn(f'<link rel="canonical" href="{url}">', page)
                self.assertIn(f'<meta property="og:url" content="{url}">', page)
                self.assertIn('property="og:image" content="https://rose-mys.github.io/assets/rose-card.png"', page)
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
