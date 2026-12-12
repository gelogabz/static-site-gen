import os
import re
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CONTENT = os.path.join(ROOT, "content")
STATIC = os.path.join(ROOT, "static")
TEMPLATE = os.path.join(ROOT, "template.html")
LINK = re.compile(r"\[[^\]]*\]\((/[^)\s]+)\)")
FOOTER_LINKS = (
    "https://gelogabz.github.io/gelobaring-intro/index.html",
    "https://gelogabz.github.io/leavenothing-blog/",
)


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


def _post_slugs():
    blog = os.path.join(CONTENT, "blog")
    return sorted(
        name
        for name in os.listdir(blog)
        if os.path.isfile(os.path.join(blog, name, "index.md"))
    )


class TestInternalLinks(unittest.TestCase):
    def test_every_post_is_listed_on_the_index(self):
        with open(os.path.join(CONTENT, "index.md"), encoding="utf-8") as f:
            index = f.read()
        for slug in _post_slugs():
            self.assertIn(f"(/blog/{slug})", index, f"post {slug} is not on the index")

    def test_images_are_webp(self):
        images = os.path.join(STATIC, "images")
        for name in os.listdir(images):
            if name.startswith("."):
                continue
            self.assertTrue(name.endswith(".webp"), f"convert {name} to webp")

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
            self.assertTrue(
                os.path.isfile(image), f"{source} links to missing {target}"
            )


class TestTemplate(unittest.TestCase):
    def test_footer_links_to_portfolio_and_journal(self):
        with open(TEMPLATE, encoding="utf-8") as f:
            template = f.read()
        for url in FOOTER_LINKS:
            self.assertIn(url, template)


if __name__ == "__main__":
    unittest.main()
