import unittest
from blockmarkdown import markdown_to_blocks


class TestMarkdownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_heading_paragraph_list(self):
        md = """# This is a heading

This is a paragraph of text.

- item one
- item two"""
        self.assertEqual(
            markdown_to_blocks(md),
            [
                "# This is a heading",
                "This is a paragraph of text.",
                "- item one\n- item two",
            ],
        )

    def test_excessive_newlines_removed(self):
        md = "first\n\n\n\nsecond\n\n\nthird"
        self.assertEqual(markdown_to_blocks(md), ["first", "second", "third"])

    def test_strips_whitespace(self):
        md = "  first block  \n\n  second block  "
        self.assertEqual(markdown_to_blocks(md), ["first block", "second block"])

    def test_empty_string(self):
        self.assertEqual(markdown_to_blocks(""), [])


if __name__ == "__main__":
    unittest.main()
