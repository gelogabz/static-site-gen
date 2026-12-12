import os
import tempfile
import unittest

from main import (
    SITE_TITLE,
    copy_static,
    generate_page,
    generate_pages_recursive,
    page_title,
)


def _write(path: str, content: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def _read(path: str) -> str:
    with open(path, encoding="utf-8") as f:
        return f.read()


class TestPageTitle(unittest.TestCase):
    def test_root_page_uses_site_title(self):
        self.assertEqual(page_title("content/index.md", "# Hey, I'm Gelo"), SITE_TITLE)

    def test_nested_page_uses_its_h1(self):
        self.assertEqual(
            page_title("content/blog/bookbot/index.md", "# bookbot, rebuilt"),
            "bookbot, rebuilt",
        )


class TestGeneratePage(unittest.TestCase):
    def test_replaces_title_content_and_basepath(self):
        with tempfile.TemporaryDirectory() as tmp:
            markdown_path = os.path.join(tmp, "index.md")
            template_path = os.path.join(tmp, "template.html")
            dest_path = os.path.join(tmp, "out", "index.html")
            _write(
                markdown_path,
                "# Hello\n\nA [link](/) and an ![image](/pic.png)\n",
            )
            _write(
                template_path,
                "<title>{{ Title }}</title>"
                '<link href="/index.css" />'
                "<article>{{ Content }}</article>",
            )

            generate_page(markdown_path, template_path, dest_path, "/repo/")

            html = _read(dest_path)
            self.assertIn("<title>Hello</title>", html)
            self.assertIn('href="/repo/index.css"', html)
            self.assertIn('href="/repo/"', html)
            self.assertIn('src="/repo/pic.png"', html)
            self.assertIn("<h1>Hello</h1>", html)
            self.assertNotIn("{{", html)

    def test_default_basepath_keeps_root_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            markdown_path = os.path.join(tmp, "index.md")
            template_path = os.path.join(tmp, "template.html")
            dest_path = os.path.join(tmp, "index.html")
            _write(markdown_path, "# Root\n")
            _write(template_path, '{{ Title }}<a href="/x">x</a>{{ Content }}')

            generate_page(markdown_path, template_path, dest_path, "/")

            html = _read(dest_path)
            self.assertIn('href="/x"', html)


class TestGeneratePagesRecursive(unittest.TestCase):
    def test_mirrors_directory_structure(self):
        with tempfile.TemporaryDirectory() as tmp:
            content = os.path.join(tmp, "content")
            template_path = os.path.join(tmp, "template.html")
            destination = os.path.join(tmp, "docs")
            _write(os.path.join(content, "index.md"), "# Home\n")
            _write(os.path.join(content, "blog", "post", "index.md"), "# Post\n")
            _write(os.path.join(content, "notes.txt"), "not markdown")
            _write(template_path, "{{ Title }}{{ Content }}")

            generate_pages_recursive(content, template_path, destination, "/")

            self.assertTrue(os.path.isfile(os.path.join(destination, "index.html")))
            self.assertTrue(
                os.path.isfile(os.path.join(destination, "blog", "post", "index.html"))
            )
            self.assertFalse(os.path.exists(os.path.join(destination, "notes.html")))


class TestCopyStatic(unittest.TestCase):
    def test_missing_source_raises_before_clearing(self):
        with tempfile.TemporaryDirectory() as tmp:
            destination = os.path.join(tmp, "docs")
            _write(os.path.join(destination, "keep.txt"), "keep")

            with self.assertRaises(FileNotFoundError):
                copy_static(os.path.join(tmp, "missing"), destination)

            self.assertTrue(os.path.isfile(os.path.join(destination, "keep.txt")))

    def test_copies_tree_skips_hidden_files_and_clears_destination(self):
        with tempfile.TemporaryDirectory() as tmp:
            source = os.path.join(tmp, "static")
            destination = os.path.join(tmp, "docs")
            _write(os.path.join(source, "index.css"), "body {}")
            _write(os.path.join(source, "nested", "pic.png"), "png")
            _write(os.path.join(source, ".DS_Store"), "junk")
            _write(os.path.join(destination, "stale.txt"), "old")

            copy_static(source, destination)

            self.assertTrue(os.path.isfile(os.path.join(destination, "index.css")))
            self.assertTrue(
                os.path.isfile(os.path.join(destination, "nested", "pic.png"))
            )
            self.assertFalse(os.path.exists(os.path.join(destination, ".DS_Store")))
            self.assertFalse(os.path.exists(os.path.join(destination, "stale.txt")))


if __name__ == "__main__":
    unittest.main()
