import unittest
from textnode import extract_markdown_images, extract_markdown_links


class TestExtractMarkdown(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)"
        )
        self.assertListEqual(
            [("image", "https://i.imgur.com/zjjcJKZ.png")], matches
        )

    def test_extract_multiple_images(self):
        text = (
            "This is text with a ![rick roll](https://i.imgur.com/aKaOqIh.gif) "
            "and ![obi wan](https://i.imgur.com/fJRm4Vk.jpeg)"
        )
        self.assertListEqual(
            [
                ("rick roll", "https://i.imgur.com/aKaOqIh.gif"),
                ("obi wan", "https://i.imgur.com/fJRm4Vk.jpeg"),
            ],
            extract_markdown_images(text),
        )

    def test_extract_no_images(self):
        self.assertListEqual([], extract_markdown_images("just plain text"))

    def test_extract_markdown_links(self):
        text = (
            "This is text with a link [to boot dev](https://www.boot.dev) and "
            "[to youtube](https://www.youtube.com/@bootdotdev)"
        )
        self.assertListEqual(
            [
                ("to boot dev", "https://www.boot.dev"),
                ("to youtube", "https://www.youtube.com/@bootdotdev"),
            ],
            extract_markdown_links(text),
        )

    def test_extract_links_ignores_images(self):
        text = "an image ![alt](https://img.png) and a link [anchor](https://link)"
        self.assertListEqual(
            [("anchor", "https://link")], extract_markdown_links(text)
        )

    def test_extract_no_links(self):
        self.assertListEqual([], extract_markdown_links("just plain text"))

    def test_extract_link_with_parentheses_in_url(self):
        text = "[Foo](https://en.wikipedia.org/wiki/Foo_(bar))"
        self.assertListEqual(
            [("Foo", "https://en.wikipedia.org/wiki/Foo_(bar)")],
            extract_markdown_links(text),
        )


if __name__ == "__main__":
    unittest.main()
