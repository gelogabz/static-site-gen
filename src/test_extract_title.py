import unittest

from blockmarkdown import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_simple_title(self):
        self.assertEqual(extract_title("# Hello"), "Hello")

    def test_strips_whitespace(self):
        self.assertEqual(extract_title("#   Spaced Title   "), "Spaced Title")

    def test_ignores_h2_and_finds_h1(self):
        md = "## Subheading\n\n# Real Title\n\nparagraph"
        self.assertEqual(extract_title(md), "Real Title")

    def test_no_h1_raises(self):
        with self.assertRaises(ValueError):
            extract_title("## Only a subheading\n\nparagraph")

    def test_empty_raises(self):
        with self.assertRaises(ValueError):
            extract_title("")

    def test_ignores_heading_like_line_inside_code_fence(self):
        md = "```\n# not the title\n```\n\n# Real Title"
        self.assertEqual(extract_title(md), "Real Title")


if __name__ == "__main__":
    unittest.main()
