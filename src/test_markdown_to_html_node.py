import unittest

from blockmarkdown import markdown_to_html_node


class TestMarkdownToHTMLNode(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
        )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
        )

    def test_heading(self):
        md = "# Heading one"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><h1>Heading one</h1></div>",
        )

    def test_multiple_headings(self):
        md = "## Second\n\n### Third"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><h2>Second</h2><h3>Third</h3></div>",
        )

    def test_quote(self):
        md = "> this is a quote\n> with two lines"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><blockquote>this is a quote with two lines</blockquote></div>",
        )

    def test_unordered_list(self):
        md = "- one\n- two **bold**"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ul><li>one</li><li>two <b>bold</b></li></ul></div>",
        )

    def test_ordered_list(self):
        md = "1. one\n2. two"
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            "<div><ol><li>one</li><li>two</li></ol></div>",
        )

    def test_full_document(self):
        md = """# Title

A paragraph with [a link](https://boot.dev).

- item one
- item two

> a wise quote

1. first
2. second
"""
        self.assertEqual(
            markdown_to_html_node(md).to_html(),
            '<div><h1>Title</h1><p>A paragraph with <a href="https://boot.dev">a link</a>.</p><ul><li>item one</li><li>item two</li></ul><blockquote>a wise quote</blockquote><ol><li>first</li><li>second</li></ol></div>',
        )


if __name__ == "__main__":
    unittest.main()
