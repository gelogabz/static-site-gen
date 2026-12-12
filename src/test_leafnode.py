import unittest

from htmlnode import LeafNode


class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a_with_props(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.google.com"})
        self.assertEqual(
            node.to_html(), '<a href="https://www.google.com">Click me!</a>'
        )

    def test_leaf_to_html_no_tag(self):
        node = LeafNode(None, "Just raw text")
        self.assertEqual(node.to_html(), "Just raw text")

    def test_leaf_to_html_no_value(self):
        node = LeafNode("p", None)
        with self.assertRaises(ValueError):
            node.to_html()

    def test_leaf_to_html_h1(self):
        node = LeafNode("h1", "A heading")
        self.assertEqual(node.to_html(), "<h1>A heading</h1>")

    def test_leaf_to_html_multiple_props(self):
        node = LeafNode(
            "a",
            "Click me!",
            {"href": "https://www.google.com", "target": "_blank"},
        )
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.google.com" target="_blank">Click me!</a>',
        )

    def test_leaf_to_html_escapes_text(self):
        node = LeafNode("p", "1 < 2 & 3 > 2")
        self.assertEqual(node.to_html(), "<p>1 &lt; 2 &amp; 3 &gt; 2</p>")

    def test_leaf_to_html_raw_text_escaped(self):
        node = LeafNode(None, "<b>not bold</b>")
        self.assertEqual(node.to_html(), "&lt;b&gt;not bold&lt;/b&gt;")


if __name__ == "__main__":
    unittest.main()
