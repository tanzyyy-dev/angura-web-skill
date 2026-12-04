"""Validate local links, anchors and sample site boundaries."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "index.html", *sorted((ROOT / "examples").rglob("*.html"))]


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.refs, self.ids = [], set()
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if "id" in attrs:
            self.ids.add(attrs["id"])
        for key in ("href", "src"):
            if key in attrs:
                self.refs.append(attrs[key])


def main():
    pages = {p.resolve(): Page(p) for p in PAGES}
    errors = []
    for path, page in pages.items():
        for ref in page.refs:
            u = urlsplit(ref)
            if u.scheme or u.netloc:
                continue
            target = (path.parent / unquote(u.path)).resolve() if u.path else path
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(ROOT) or not target.is_file():
                errors.append(f"{path.relative_to(ROOT)} -> {ref}")
            elif u.fragment and (target not in pages or unquote(u.fragment) not in pages[target].ids):
                errors.append(f"missing anchor: {ref} in {path.relative_to(ROOT)}")
    for path in PAGES[1:]:
        body = path.read_text(encoding="utf-8")
        if any(term in body for term in ("MISSION", "ソース表示", "SKILL.md", "正解経路")):
            errors.append(f"game or skill UI in {path.relative_to(ROOT)}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"OK: {len(pages)} HTML pages")


if __name__ == "__main__":
    main()
