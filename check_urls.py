"""Check the rendered production site before publishing an image."""
from html.parser import HTMLParser
from pathlib import Path
from xml.etree import ElementTree

BASE = "https://tradetally.io/docs/"
SITE = Path("site")


class CanonicalLinks(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "link" and attrs.get("rel") == "canonical":
            self.links.append(attrs.get("href"))


pages = set()
for page in SITE.rglob("index.html"):
    url = BASE + page.relative_to(SITE).as_posix().removesuffix("index.html")
    parser = CanonicalLinks()
    html = page.read_text(encoding="utf-8")
    parser.feed(html)
    if parser.links != [url] or "/livereload/" in html:
        raise SystemExit(f"{page}: expected static page with canonical {url}, got {parser.links}")
    pages.add(url)

sitemap = ElementTree.parse(SITE / "sitemap.xml")
urls = [node.text for node in sitemap.findall("{*}url/{*}loc")]
if BASE not in pages or set(urls) != pages or len(urls) != len(pages):
    raise SystemExit(f"Sitemap mismatch or duplicate URLs: {pages.symmetric_difference(urls)}")
print(f"Checked {len(pages)} canonical links and sitemap entries.")
