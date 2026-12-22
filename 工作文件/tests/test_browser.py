"""Browser regression tests. All requests stay local, including analytics and embeds."""

import unittest
from pathlib import Path
from urllib.parse import unquote, urlsplit

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[2]
BASE = "https://site.test/"


def local_only(route):
    url = urlsplit(route.request.url)
    path = (ROOT / unquote(url.path).lstrip("/")).resolve()
    if url.netloc != "site.test" or not path.is_relative_to(ROOT):
        route.abort()
        return
    if path.is_dir():
        path /= "index.html"
    if path.is_file():
        route.fulfill(path=path)
    else:
        route.fulfill(status=404, body="Not found")


class BrowserTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pw = sync_playwright().start()
        cls.addClassCleanup(pw.stop)
        cls.browser = pw.chromium.launch()
        cls.addClassCleanup(cls.browser.close)

    def open_page(self, width=390, touch=True, motion="reduce", init=None):
        page = self.browser.new_page(
            viewport={"width": width, "height": 844},
            has_touch=touch, is_mobile=touch, reduced_motion=motion,
        )
        self.addCleanup(page.close)
        errors = []
        page.on("pageerror", lambda error: errors.append(str(error)))
        self.addCleanup(self.assertEqual, errors, [])
        page.set_default_timeout(4000)
        page.route("**/*", local_only)
        if init:
            page.add_init_script(init)
        page.goto(BASE)
        return page

    def star(self, page, slug="shapesound"):
        sky = page.locator("#sky canvas")
        sky.scroll_into_view_if_needed()
        box = sky.bounding_box()
        pos = page.evaluate("""slug => JSON.parse(document.getElementById('stars-data')
            .textContent).stars.find(s => s.slug === slug)""", slug)
        return (box["x"] + pos["x"] * box["width"], box["y"] + pos["y"] * box["height"])

    def test_tap_twice_opens_the_selected_project(self):
        page = self.open_page()
        xy = self.star(page)
        page.touchscreen.tap(*xy)
        page.wait_for_timeout(220)
        self.assertEqual(page.url, BASE)
        page.touchscreen.tap(*xy)
        page.wait_for_url(BASE + "projects/shapesound/")

    def test_desktop_click_plays_double_click_opens(self):
        page = self.open_page(1440, False)
        xy = self.star(page)
        page.mouse.click(*xy)
        page.wait_for_timeout(500)
        self.assertEqual(page.url, BASE)
        page.mouse.dblclick(*xy)
        page.wait_for_url(BASE + "projects/shapesound/")

    def test_research_project_uses_full_question_and_bilingual_diagram(self):
        page = self.open_page(390)
        page.goto(BASE + "about/")
        page.locator('a[href="../projects/prompt-emotion/"]:visible').click()
        page.wait_for_url(BASE + "projects/prompt-emotion/")
        diagram = page.locator(".dh-art svg")
        for lang in ("en", "zh"):
            if lang == "zh":
                page.locator(".lang-btn").click()
            heading = page.locator("h1 ." + lang).inner_text()
            self.assertEqual(page.title(), heading + " · Rose")
            self.assertNotEqual(heading, page.locator(".crumb > ." + lang).last.inner_text())
            self.assertEqual(diagram.get_attribute("aria-label"), diagram.get_attribute("data-label-" + lang))
            self.assertEqual(diagram.locator("tspan." + lang + ":visible").count(), 6)
            other = "en" if lang == "zh" else "zh"
            self.assertEqual(diagram.locator("tspan." + other + ":visible").count(), 0)
            self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    def test_preferences_and_writing_navigation(self):
        page = self.open_page()
        page.locator(".lang-btn").click()
        page.locator(".theme-btn").click()
        page.locator(".nav a[href='writing/']").click()
        page.locator(".post-list h2 a").first.click()
        self.assertEqual(page.locator("html").get_attribute("lang"), "zh-CN")
        self.assertEqual(page.locator("html").get_attribute("data-theme"), "light")
        self.assertIn("文章", page.locator(".nav [aria-current]").inner_text())
        self.assertEqual(page.title(), page.locator('meta[name="title-zh"]').get_attribute("content"))

    def test_double_click_preview_navigates_files(self):
        page = self.browser.new_page()
        self.addCleanup(page.close)
        page.set_default_timeout(5000)
        page.route("https://**/*", lambda route: route.abort())
        page.goto((ROOT / "index.html").as_uri())
        page.locator(".nav a").nth(3).click()
        page.wait_for_url((ROOT / "writing/index.html").as_uri())
        article = page.locator(".post-list h2 a").first
        target = article.evaluate("link => link.href")
        self.assertTrue(target.endswith("/index.html"))
        self.assertNotEqual(target, page.url)
        article.click()
        page.wait_for_url(target)
        page.locator(".dlayout .prose h2").first.wait_for(state="visible")

    def test_writing_covers_open_the_corresponding_articles(self):
        page = self.open_page(1440, False)
        page.goto(BASE + "writing/")
        rows = page.locator(".post-list li")
        for i in range(rows.count()):
            row = rows.nth(i)
            cover = row.locator(".post-cover img")
            cover.scroll_into_view_if_needed()
            self.assertEqual(cover.evaluate("async img => {await img.decode(); return [img.naturalWidth, img.naturalHeight]}"),
                             [1200, 675])
            target = row.locator("h2 a").evaluate("link => link.href")
            image = cover.evaluate("img => img.src")
            rect = cover.bounding_box()
            page.mouse.click(rect["x"] + rect["width"]/2, rect["y"] + rect["height"]/2)
            page.wait_for_url(target)
            meta = page.locator('meta[property="og:image"]').get_attribute("content")
            self.assertEqual(meta, image.replace(BASE, "https://rose-mys.github.io/"))
            page.goto(BASE + "writing/")

    def test_writing_cover_layout(self):
        page = self.open_page(375)
        page.goto(BASE + "writing/")
        for width in (320, 375, 680, 681, 820, 1024, 1440):
            page.set_viewport_size({"width": width, "height": 900})
            for lang in ("en", "zh"):
                with self.subTest(width=width, lang=lang):
                    self.assertEqual(page.locator("html").get_attribute("data-lang"), lang)
                    self.assertTrue(page.evaluate("""() => Array.from(document.querySelectorAll(".post-list li"))
                      .every(row => {
                        const art = row.querySelector(".post-cover").getBoundingClientRect();
                        const text = row.querySelector(".post-copy").getBoundingClientRect();
                        return text.right <= innerWidth && (innerWidth <= 680 ? art.bottom < text.top : art.right < text.left);
                      })"""))
                    page.locator(".lang-btn").click()

    def test_mobile_navigation_fits_both_languages(self):
        page = self.open_page()
        for width in [320, 360, 375, 390, 414, 480, 481]:
            page.set_viewport_size({"width": width, "height": 844})
            for lang in ("en", "zh"):
                with self.subTest(width=width, lang=lang):
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), width)
                    button = page.locator(".lang-btn").bounding_box()
                    self.assertLessEqual(button["x"] + button["width"], width)
                page.locator(".lang-btn").click()

    def test_plain_wheel_scrubs_feature_in_both_directions(self):
        page = self.open_page(1440, False)
        stage = page.locator(".fstage")
        stage.scroll_into_view_if_needed()
        stage.hover()
        before = page.evaluate("scrollY")
        progress = "parseFloat(document.querySelector('.ftab.is-active .fill').style.width)"
        page.mouse.wheel(0, 325)
        page.wait_for_function(f"{progress} === 50")
        page.mouse.wheel(0, -130)
        page.wait_for_function(f"{progress} === 30")
        self.assertEqual(page.locator(".fcur").inner_text(), "01")
        self.assertEqual(page.evaluate("scrollY"), before)
        page.mouse.wheel(0, 500)
        page.wait_for_function("document.querySelector('.fcur').textContent === '02'")
        page.wait_for_timeout(500)
        page.mouse.wheel(0, -120)
        page.wait_for_function("document.querySelector('.fcur').textContent === '01'")
        self.assertEqual(page.evaluate("scrollY"), before)

    def test_wheel_hands_back_page_scroll_at_both_ends(self):
        page = self.open_page(1440, False)
        stage = page.locator(".fstage")
        stage.scroll_into_view_if_needed()
        stage.hover()
        before = page.evaluate("scrollY")
        page.mouse.wheel(0, -160)
        page.wait_for_function("y => scrollY < y", arg=before)
        page.locator(".ftab").last.click()
        stage.scroll_into_view_if_needed()
        stage.hover()
        page.wait_for_timeout(500)
        before = page.evaluate("scrollY")
        page.mouse.wheel(0, 720)
        page.wait_for_function("document.querySelector('.ftab.is-active .fill').style.width === '100%'")
        self.assertEqual(page.evaluate("scrollY"), before)
        page.mouse.wheel(0, 160)
        page.wait_for_function("y => scrollY > y", arg=before)

    def test_tap_other_star_changes_selection_and_drag_cancels(self):
        page = self.open_page(motion="no-preference")
        xy = self.star(page)
        other = self.star(page, "run-haoge-run")
        page.touchscreen.tap(*xy)
        page.touchscreen.tap(*other)
        page.wait_for_timeout(225)
        self.assertEqual(page.url, BASE)
        touch = page.context.new_cdp_session(page)
        x, y = other
        for event, points in [
            ("touchStart", [{"x": x, "y": y}]),
            ("touchMove", [{"x": x + 60, "y": y}]),
            ("touchEnd", []),
        ]:
            touch.send("Input.dispatchTouchEvent", {"type": event, "touchPoints": points})
        page.wait_for_timeout(250)
        self.assertEqual(page.url, BASE)
        self.assertNotIn("grabbing", page.locator("#sky canvas").get_attribute("class") or "")

    def test_touch_cancel_is_not_a_second_tap(self):
        page = self.open_page()
        x, y = self.star(page)
        page.touchscreen.tap(x, y)
        touch = page.context.new_cdp_session(page)
        touch.send("Input.dispatchTouchEvent", {"type": "touchStart", "touchPoints": [{"x": x, "y": y}]})
        touch.send("Input.dispatchTouchEvent", {"type": "touchCancel", "touchPoints": []})
        page.wait_for_timeout(250)
        self.assertEqual(page.url, BASE)
        page.touchscreen.tap(x, y)
        page.wait_for_timeout(250)
        self.assertEqual(page.url, BASE)
        page.touchscreen.tap(x, y)
        page.wait_for_url(BASE + "projects/shapesound/")

    def test_star_keyboard_and_mute_setting(self):
        page = self.open_page(1366, False)
        mute = page.locator(".sky-mute")
        mute.click()
        self.assertEqual(mute.get_attribute("aria-pressed"), "true")
        page.reload()
        self.assertEqual(mute.get_attribute("aria-pressed"), "true")
        canvas = page.locator("#sky canvas")
        canvas.focus()
        canvas.press("ArrowRight")
        self.assertIn("Run Haoge Run", page.locator("#sky-status").text_content())
        canvas.press("Space")
        canvas.press("Enter")
        page.wait_for_url(BASE + "projects/run-haoge-run/")

    def test_feature_keyboard_and_horizontal_wheel(self):
        page = self.open_page(1440, False)
        tab = page.locator(".ftab").first
        tab.focus()
        tab.press("ArrowRight")
        self.assertEqual(page.locator(".ftab:focus").get_attribute("aria-selected"), "true")
        self.assertEqual(page.locator(".fcur").inner_text(), "02")
        page.keyboard.press("Home")
        self.assertEqual(page.locator(".fcur").inner_text(), "01")
        page.locator(".fstage").hover()
        page.wait_for_timeout(500)
        page.mouse.wheel(720, 0)
        page.wait_for_function("document.querySelector('.fcur').textContent === '02'")

    def test_reduced_motion_repaints_on_resize_and_theme_change_only(self):
        page = self.open_page(init="""
          window.paints = 0;
          const clear = CanvasRenderingContext2D.prototype.clearRect;
          CanvasRenderingContext2D.prototype.clearRect = function(...args) {
            if (this.canvas.matches('.bg-sky')) window.paints++;
            return clear.apply(this, args);
          };
        """)
        page.wait_for_function("paints > 0")
        page.wait_for_timeout(150)
        before = page.evaluate("paints")
        page.wait_for_timeout(200)
        self.assertEqual(page.evaluate("paints"), before)
        page.locator(".theme-btn").click()
        page.wait_for_function("n => paints > n", arg=before)
        before = page.evaluate("paints")
        page.set_viewport_size({"width": 360, "height": 740})
        page.wait_for_function("n => paints > n", arg=before)
        before = page.evaluate("paints")
        page.emulate_media(reduced_motion="no-preference")
        page.wait_for_function("n => paints > n + 3", arg=before)

    def test_touch_ripples_keep_animating_after_resize(self):
        page = self.open_page(motion="no-preference", init="""
          window.rings = 0;
          const arc = CanvasRenderingContext2D.prototype.arc;
          CanvasRenderingContext2D.prototype.arc = function(x, y, radius, ...args) {
            if (this.canvas.matches('.bg-sky') && radius > 45) window.rings++;
            return arc.call(this, x, y, radius, ...args);
          };
        """)
        page.touchscreen.tap(12, 180)
        page.wait_for_function("rings > 1")
        page.set_viewport_size({"width": 360, "height": 720})
        page.wait_for_timeout(1500)
        before = page.evaluate("rings")
        page.touchscreen.tap(12, 185)
        page.wait_for_function("n => rings > n + 1", arg=before)

    def test_slideshow_pause_and_resume(self):
        page = self.open_page(1366, False, motion="no-preference")
        toggle = page.locator(".auto-toggle")
        toggle.click()
        page.mouse.move(1, 1)
        self.assertEqual(toggle.get_attribute("aria-pressed"), "true")
        toggle.click()
        page.mouse.move(1, 1)
        progress = "document.querySelector('.ftab.is-active .fill').style.width"
        page.wait_for_function(f"parseFloat({progress}) > 1")
        toggle.click()
        page.mouse.move(1, 1)
        page.wait_for_timeout(800)
        before = page.evaluate(progress)
        page.wait_for_timeout(320)
        self.assertEqual(page.evaluate(progress), before)
        page.emulate_media(reduced_motion="reduce")
        self.assertFalse(toggle.is_visible())

    def test_article_toc_and_training_control(self):
        page = self.open_page(1440, False)
        page.goto(BASE + "writing/modules-and-big-picture/")
        links = page.locator(".toc li a")
        self.assertGreater(links.count(), 2)
        link = links.nth(1)
        href = link.get_attribute("href")
        link.click()
        self.assertTrue(page.url.endswith(href))
        self.assertTrue(page.locator(href).is_visible())
        page.goto(BASE + "projects/auto-transcription/")
        slider = page.locator(".cmp-range").first
        slider.focus()
        old_value = slider.input_value()
        slider.press("ArrowRight")
        self.assertNotEqual(slider.input_value(), old_value)
        self.assertEqual(page.locator(".cmp").first.evaluate("e=>e.style.getPropertyValue('--pos')"),
                         slider.input_value() + "%")

    def test_every_page_fits_narrow_screens(self):
        page = self.open_page(320)
        files = [ROOT / "index.html", ROOT / "open-source/index.html", *(ROOT / "about").rglob("index.html"),
                 *(ROOT / "projects").rglob("index.html"), *(ROOT / "writing").rglob("index.html")]
        for file in files:
            if file.parent.name == "play":
                continue
            url = BASE + file.relative_to(ROOT).as_posix().removesuffix("index.html")
            page.goto(url)
            with self.subTest(url=url):
                for lang in ("en", "zh"):
                    self.assertEqual(page.locator("html").get_attribute("data-lang"), lang)
                    self.assertLessEqual(page.evaluate("document.documentElement.scrollWidth"), 320)
                    page.locator(".lang-btn").evaluate("button => button.click()")

    def test_community_map_and_repository_filter(self):
        page = self.open_page(390)
        page.locator('[data-map="community"]').click()
        chart = page.locator("#sky canvas")
        chart.focus()
        chart.press(" ")
        self.assertIn("apache/dolphinscheduler", page.locator("#sky-status").text_content())
        chart.press("Enter")
        page.wait_for_url("**/open-source/?repo=*#timeline")
        self.assertEqual(page.locator("#repository").input_value(), "apache/dolphinscheduler")
        self.assertEqual(page.locator('#timeline li:visible:not([data-repo="apache/dolphinscheduler"])').count(), 0)
        page.locator('[data-filter="merged"]').click()
        self.assertGreaterEqual(page.locator("#timeline li:visible").count(), 3)
        self.assertEqual(page.locator('#timeline li:visible:not([data-state="merged"])').count(), 0)
        page.locator("#scope").select_option("team")
        self.assertTrue(page.locator(".no-results").is_visible())
        page.locator(".no-results button").click()
        page.locator('[data-filter="issue"]').click()
        self.assertGreater(page.locator("#timeline li:visible").count(), 0)
        self.assertEqual(page.locator('#timeline li:visible:not([data-kind="issue"])').count(), 0)
        page.locator(".lang-btn").click()
        self.assertIn("全部仓库", page.locator("#repository").text_content())

    def test_switch_back_to_project_chart_with_touch(self):
        page = self.open_page(365)
        page.locator('[data-map="community"]').tap()
        canvas = page.locator("#sky canvas")
        canvas.scroll_into_view_if_needed()
        box = canvas.bounding_box()
        page.touchscreen.tap(box["x"] + .15*box["width"], box["y"] + .28*box["height"])
        page.locator('[data-map="projects"]').tap()
        xy = self.star(page)
        page.touchscreen.tap(*xy)
        page.touchscreen.tap(*xy)
        page.wait_for_url(BASE + "projects/shapesound/")

    def test_windinput_star_to_review_notes(self):
        for width, touch, lang in [(390, True, "zh"), (1366, False, "en")]:
            with self.subTest(width=width):
                page = self.open_page(width, touch, init=f"localStorage.setItem('lang', '{lang}')")
                page.locator('[data-map="community"]').click()
                sky = page.locator("#sky canvas")
                sky.scroll_into_view_if_needed()
                box = sky.bounding_box()
                star = page.evaluate("""JSON.parse(document.getElementById('stars-data')
                    .textContent).community.stars.find(s => s.slug === 'huanfeng/WindInput')""")
                xy = (box["x"] + star["x"] * box["width"], box["y"] + star["y"] * box["height"])
                if touch:
                    page.touchscreen.tap(*xy)
                    page.touchscreen.tap(*xy)
                else:
                    page.mouse.dblclick(*xy)
                page.wait_for_url(BASE + "open-source/#windinput")
                self.assertTrue(page.locator("#windinput details[open]").is_visible())
                page.locator("#windinput .related").click()
                page.wait_for_url(BASE + "writing/windinput-review/")
                self.assertTrue(page.locator(f"h1 .{lang}").is_visible())
                self.assertTrue(page.evaluate("document.documentElement.scrollWidth <= innerWidth"))

    def test_open_source_calendar_and_details(self):
        page = self.open_page(1366, False)
        page.locator('.highlight[href="open-source/#dolphinscheduler"]').click()
        page.wait_for_url(BASE + "open-source/#dolphinscheduler")
        self.assertTrue(page.locator("#dolphinscheduler details[open]").is_visible())
        self.assertEqual(page.locator(".day").count(), 365)
        last = page.locator(".day").last
        last.focus()
        last.press("ArrowLeft")
        self.assertIn(page.locator(".day").nth(-8).get_attribute("data-date"),
                      page.locator(".legend output").inner_text())
        page.locator(".day:focus").press("Home")
        self.assertTrue(page.locator(".day").first.evaluate("e => e === document.activeElement"))
        page.locator(".lang-btn").click()
        self.assertIn("次贡献", page.locator(".legend output").inner_text())

    def test_star_chart_pauses_offscreen_and_resumes(self):
        page = self.open_page(motion="no-preference", init="""
          window.framesDrawn = 0;
          const clear = CanvasRenderingContext2D.prototype.clearRect;
          CanvasRenderingContext2D.prototype.clearRect = function(...args) {
            if (this.canvas.closest('#sky')) window.framesDrawn++;
            return clear.apply(this, args);
          };
        """)
        page.wait_for_function("framesDrawn > 2")
        page.evaluate("scrollTo({top: document.body.scrollHeight, behavior:'instant'})")
        page.wait_for_function("document.querySelector('#sky').getBoundingClientRect().bottom < 0")
        page.wait_for_timeout(180)
        paused = page.evaluate("framesDrawn")
        page.wait_for_timeout(300)
        self.assertEqual(page.evaluate("framesDrawn"), paused)
        page.locator("#sky").scroll_into_view_if_needed()
        page.wait_for_function("n => framesDrawn > n + 2", arg=paused)
