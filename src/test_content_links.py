import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
STATIC = os.path.join(ROOT, "static")
LINK = re.compile(r"\[[^\]]*\]\((/[^)\s]+)\)")


def _internal_links():
    for dirpath, _, filenames in os.walk(CONTENT):
        for name in filenames:
            if not name.endswith(".md"):
                continue
            path = os.path.join(dirpath, name)
            with open(path, encoding="utf-8") as f:
                source = os.path.relpath(path, ROOT)
                for target in LINK.findall(f.read()):
                    yield source, target


class TestInternalLinks(unittest.TestCase):
    def test_every_page_link_has_a_source_page(self):
        for source, target in _internal_links():
            if target.startswith("/images/"):
                continue
            page = os.path.join(CONTENT, target.strip("/"), "index.md")
            self.assertTrue(os.path.isfile(page), f"{source} links to missing {target}")

    def test_every_image_link_has_a_static_file(self):
        for source, target in _internal_links():
            if not target.startswith("/images/"):
                continue
            image = os.path.join(STATIC, target.lstrip("/"))
            self.assertTrue(os.path.isfile(image), f"{source} links to missing {target}")


if __name__ == "__main__":
    unittest.main()
