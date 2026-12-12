import unittest

from textnode import TextNode, TextType, split_nodes_delimiter


class TestSplitNodesDelimiter(unittest.TestCase):
    def test_code_split(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ],
        )

    def test_bold_split(self):
        node = TextNode("This is text with a **bolded phrase** in it", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "**", TextType.BOLD)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("bolded phrase", TextType.BOLD),
                TextNode(" in it", TextType.TEXT),
            ],
        )

    def test_italic_split(self):
        node = TextNode("This is an _italic word_ here", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is an ", TextType.TEXT),
                TextNode("italic word", TextType.ITALIC),
                TextNode(" here", TextType.TEXT),
            ],
        )

    def test_multiple_delimited_segments(self):
        node = TextNode("a `one` b `two` c", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("a ", TextType.TEXT),
                TextNode("one", TextType.CODE),
                TextNode(" b ", TextType.TEXT),
                TextNode("two", TextType.CODE),
                TextNode(" c", TextType.TEXT),
            ],
        )

    def test_non_text_nodes_untouched(self):
        bold = TextNode("already bold", TextType.BOLD)
        text = TextNode("plain `code` text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([bold, text], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("already bold", TextType.BOLD),
                TextNode("plain ", TextType.TEXT),
                TextNode("code", TextType.CODE),
                TextNode(" text", TextType.TEXT),
            ],
        )

    def test_no_delimiter_present(self):
        node = TextNode("just plain text", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(new_nodes, [TextNode("just plain text", TextType.TEXT)])

    def test_unmatched_delimiter_raises(self):
        node = TextNode("this has a `broken code block", TextType.TEXT)
        with self.assertRaises(ValueError):
            split_nodes_delimiter([node], "`", TextType.CODE)

    def test_delimiter_at_start_and_end(self):
        node = TextNode("`code` middle `more`", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("code", TextType.CODE),
                TextNode(" middle ", TextType.TEXT),
                TextNode("more", TextType.CODE),
            ],
        )

    def test_empty_list(self):
        self.assertEqual(split_nodes_delimiter([], "`", TextType.CODE), [])

    def test_snake_case_is_not_italic(self):
        node = TextNode("the snake_case_name stays literal", TextType.TEXT)
        self.assertEqual(
            split_nodes_delimiter([node], "_", TextType.ITALIC),
            [TextNode("the snake_case_name stays literal", TextType.TEXT)],
        )


if __name__ == "__main__":
    unittest.main()
