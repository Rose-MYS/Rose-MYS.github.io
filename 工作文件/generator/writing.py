"""Render bilingual articles and the reverse-chronological Writing index."""

import re
import tomllib
from html import unescape

from layout import B, CONTENT, Page, prose


def load_articles():
    articles = []
    for file in sorted((CONTENT / "articles").glob("*.html")):
        text = file.read_text("utf-8")
        header, sep, body = text.removeprefix("+++\n").partition("\n+++\n")
        if not text.startswith("+++\n") or not sep or not body.strip():
            raise ValueError(f"{file.name}: expected +++ TOML header +++ and article body")
        article = tomllib.loads(header)
        if "cover" in article:
            if not re.fullmatch(r"[a-z0-9-]+\.jpg", article["cover"]):
                raise ValueError(f"{file.name}: cover should be a local JPEG filename")
            article["cover"] = "assets/writing/" + article["cover"]
        articles.append(dict(article, date=str(article["date"]), slug=file.stem, body=body.strip()))
    return articles


def listing_entry(article, *, first=False):
    # The title link covers the entire row, with only one keyboard stop.
    art = ""
    if cover := article.get("cover"):
        priority = 'fetchpriority="high"' if first else 'loading="lazy"'
        art = (f'<div class="post-cover"><img src="../{cover}" width="1200" height="675" alt="" '
               f'{priority} decoding="async"></div>')
    summary = [text.removeprefix(category + " · ")
               for text, category in zip(article["summary"], article["category"])]
    return f"""    <li>
      {art}
      <div class="post-copy">
        <div class="post-meta"><span>{B(*article['category'])}</span><time datetime="{article['date']}">{article['date']}</time></div>
        <h2><a href="{article['slug']}/">{B(*article['title'])}</a></h2>
        <p>{B(*summary)}</p>
      </div>
      <span class="post-go" aria-hidden="true">→</span>
    </li>"""


def writing_page(articles):
    ordered = sorted(articles, key=lambda a: (a["date"], a["slug"]), reverse=True)
    entries = "\n".join(listing_entry(a, first=i == 0) for i, a in enumerate(ordered))
    body = f"""<section class="phead post-intro"><div class="wrap">
  <a class="back" href="../" data-back><i>←</i> {B("首页", "Home")}</a>
  <div class="post-heading">
    <h1>{B("文章", "Writing")}</h1>
    <p class="sub">{B("一些想法和尝试的记录。", "Notes on ideas and experiments.")}</p>
  </div>
</div></section>
<section class="wrap">
  <ul class="post-list">
{entries}
  </ul>
</section>"""
    return Page("writing/index.html", "文章 · Rose", "Writing · Rose", body,
                "Rose 的文章。", "Notes on ideas and experiments.")


def article_page(article):
    title_zh, title_en = article.get("browser_title", article["title"])
    article_body = "\n\n" + article["body"] + "\n\n  "
    body = f"""<section class="phead"><div class="wrap">
  <a class="back" href="../../writing/" data-back><i>←</i> {B("返回", "Back")}</a>
  <p class="crumb"><a href="../../">{B("首页", "Home")}</a> <span>/</span> <a href="../../writing/">{B("文章", "Writing")}</a></p>
  <p class="meta"><span>{B(*article['category'])}</span><span class="sep"></span><span class="st since">{article['date']}</span></p>
  <h1>{B(*article.get('heading', article['title']))}</h1>
  <p class="sub">{B(*article.get('subtitle', article['summary']))}</p>
</div></section>
<section class="wrap">
  {prose(article_body)}
</section>"""
    return Page(f"writing/{article['slug']}/index.html", f"{unescape(title_zh)} · Rose",
                f"{unescape(title_en)} · Rose", body,
                article.get("description", unescape(article["summary"][0])),
                unescape(article["summary"][1]), kind="article", cover=article.get("cover"))
