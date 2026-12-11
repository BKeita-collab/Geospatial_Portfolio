"""Check the generated portfolio and its links without network access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
from xml.etree import ElementTree

from _build import PUBLIC_BASE, ROOT, SECTIONS, main as check_build, page_path, public_url


REPO_URL = urljoin(PUBLIC_BASE, "../")
REPO_ROOT = ROOT.parent


class Page(HTMLParser):
    def __init__(self, path):
        super().__init__()
        self.path = path
        self.ids = set()
        self.references = []
        self.alternates = {}
        self.canonicals = []
        self.language = None
        self.heading_count = 0
        self.current_count = 0
        self.feed(path.read_text(encoding="utf-8"))

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        identifier = attributes.get("id")
        if identifier:
            assert identifier not in self.ids, f"{self.path}: duplicate #{identifier}"
            self.ids.add(identifier)
        if tag == "html":
            self.language = attributes.get("lang")
        if tag == "h1":
            self.heading_count += 1
        if attributes.get("aria-current") == "page":
            self.current_count += 1
        if tag in {"a", "img", "link", "script"}:
            target = attributes.get("href") or attributes.get("src")
            assert target, f"{self.path}: missing URL on {tag}"
            self.references.append(target)
        if tag == "img":
            assert attributes.get("alt"), f"{self.path}: missing image description"
        if tag == "link" and attributes.get("rel") == "alternate":
            self.alternates[attributes["hreflang"]] = attributes["href"]
        if tag == "link" and attributes.get("rel") == "canonical":
            self.canonicals.append(attributes["href"])


def check():
    check_build(check=True)
    pages = {
        public_url(section, lang): Page(ROOT / page_path(section, lang))
        for lang in ("fr", "en") for section, *_ in SECTIONS
    }
    for lang in ("fr", "en"):
        for section, *_ in SECTIONS:
            canonical = public_url(section, lang)
            page = pages[canonical]
            assert page.canonicals == [canonical], page.path
            assert page.alternates == {
                "fr": public_url(section, "fr"),
                "en": public_url(section, "en"),
                "x-default": public_url(section, "fr"),
            }, page.path
            assert page.language == lang and page.heading_count == page.current_count == 1, page.path
            for reference in page.references:
                target = urlsplit(urljoin(canonical, reference))
                assert target.scheme == "https", (page.path, reference)
                address = target._replace(query="", fragment="").geturl()
                if not address.startswith(REPO_URL):
                    continue
                if address in pages:
                    if target.fragment:
                        assert target.fragment in pages[address].ids, (page.path, reference)
                    continue
                file = REPO_ROOT / address.removeprefix(REPO_URL)
                assert file.is_file(), (page.path, reference)
    sitemap = ElementTree.parse(ROOT / "sitemap.xml")
    urls = [node.text for node in sitemap.findall(".//{*}loc")]
    assert len(urls) == len(pages) and set(urls) == set(pages), "Incomplete sitemap"
    print(f"{len(pages)} pages: build, language metadata, sitemap, navigation, anchors and assets OK.")


if __name__ == "__main__":
    check()
