"""Check the clean Pages artifact, including the PDF target, before upload."""
import json
import os
import re
from html.parser import HTMLParser
from pathlib import Path

class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.hrefs = []
        self.controls = []
        self.feed(path.read_text(encoding="utf-8"))
        self.close()

    def handle_starttag(self, tag, attrs):
        if "data-question" in dict(attrs):
            self.controls.append(dict(attrs)["data-question"])
        if tag == "a":
            self.hrefs.append(dict(attrs)["href"])


site = Path("output")
version = Path("VERSION").read_text().strip()
download = (
    f"https://github.com/shangqin/LeetcodeHot100/releases/download/{version}/"
    f"LeetcodeHot100-{version}.pdf"
)
lessons = json.loads(Path("list.json").read_text())
names = {
    f"{int(q['questionFrontendId']):03}-{q['titleSlug']}.html"
    for q in lessons
}
assert len(names) == 100
assert {p.name for p in site.glob("*.html")} == names | {"index.html"}
if os.environ.get("GITHUB_ACTIONS"):
    assert not list(site.rglob("*.pdf")), "Pages only serves HTML"
index = Page(site / "index.html")
assert set(index.hrefs) >= names
assert sorted(index.controls) == sorted(q['questionFrontendId'] for q in lessons)
for path in site.glob("*.html"):
    page = Page(path)
    links = page.hrefs
    assert download in links, f"Missing release link in {path}"
    for link in links:
        if link.startswith(("https://", "#")):
            continue
        assert (site / link.partition("#")[0]).is_file(), (path, link)
    if path.name != "index.html":
        assert "index.html" in links, path
        assert page.controls == [str(int(path.name.split("-")[0]))], path
assert len(re.findall(r'class="entry"', (site / "index.html").read_text())) == 100
print("100 lessons, local links and versioned PDF links verified")
