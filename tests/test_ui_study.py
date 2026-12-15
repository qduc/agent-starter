"""The comparison should work from a local checkout, including without JS."""

from html.parser import HTMLParser
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
STUDY = ROOT / "docs/ui-study"


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.links = []

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if "id" in attributes:
            self.ids.add(attributes["id"])
        if tag in ("a", "img", "link", "script"):
            self.links.append((tag, attributes))


class StudyTest(unittest.TestCase):
    def test_offline_comparisons(self):
        for filename in ("first-screens.html", "index.html", "first-delivery.html"):
            with self.subTest(page=filename):
                self.check_page(STUDY / filename)

    def check_page(self, path):
        page = Links()
        page.feed(path.read_text(encoding="utf-8"))
        page.close()
        self.assertTrue(any("data-caption" in attrs for _, attrs in page.links))
        for tag, attrs in page.links:
            link = attrs.get("href") or attrs.get("src")
            with self.subTest(link=link):
                self.assertTrue(link)
                if link.startswith("#"):
                    self.assertIn(link[1:], page.ids)
                    continue
                target = (path.parent / link).resolve()
                self.assertTrue(target.is_relative_to(ROOT) and target.is_file(), link)
                if tag == "img":
                    self.assertTrue(attrs.get("alt"), link)
                if "data-caption" in attrs:
                    self.assertTrue(attrs.get("data-alt") and attrs["data-caption"], link)
