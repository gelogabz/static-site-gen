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

    def test_blank_line_inside_code_fence_kept(self):
        md = """intro

```
line one

line two
```

outro"""
        self.assertEqual(
            markdown_to_blocks(md),
            ["intro", "```\nline one\n\nline two\n```", "outro"],
        )

    def test_inline_backticks_inside_fence_do_not_close_it(self):
        md = """```
use ``` inside code
still code
```"""
        self.assertEqual(
            markdown_to_blocks(md), ["```\nuse ``` inside code\nstill code\n```"]
        )

    def test_fence_inside_paragraph_does_not_open(self):
        md = """a paragraph
``` not a fence

next block"""
        self.assertEqual(
            markdown_to_blocks(md), ["a paragraph\n``` not a fence", "next block"]
        )

    def test_heading_starts_new_block_without_blank_line(self):
        md = """# Title
Intro text under the title"""
        self.assertEqual(
            markdown_to_blocks(md), ["# Title", "Intro text under the title"]
        )


if __name__ == "__main__":
    unittest.main()
