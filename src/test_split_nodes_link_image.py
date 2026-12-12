import unittest

from textnode import (
    TextNode,
    TextType,
    split_nodes_image,
    split_nodes_link,
)


class TestSplitNodesImage(unittest.TestCase):
    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_nodes_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode(
                    "second image",
                    TextType.IMAGE,
                    "https://i.imgur.com/3elNhQu.png",
                ),
            ],
            new_nodes,
        )

    def test_split_image_at_start(self):
        node = TextNode(
            "![first](https://i.imgur.com/a.png) trailing text", TextType.TEXT
        )
        self.assertListEqual(
            [
                TextNode("first", TextType.IMAGE, "https://i.imgur.com/a.png"),
                TextNode(" trailing text", TextType.TEXT),
            ],
            split_nodes_image([node]),
        )

    def test_split_image_at_end(self):
        node = TextNode(
            "leading text ![last](https://i.imgur.com/a.png)", TextType.TEXT
        )
        self.assertListEqual(
            [
                TextNode("leading text ", TextType.TEXT),
                TextNode("last", TextType.IMAGE, "https://i.imgur.com/a.png"),
            ],
            split_nodes_image([node]),
        )

    def test_no_images(self):
        node = TextNode("just plain text", TextType.TEXT)
        self.assertListEqual([node], split_nodes_image([node]))

    def test_non_text_untouched(self):
        bold = TextNode("bold", TextType.BOLD)
        node = TextNode("an ![img](https://i.imgur.com/a.png) here", TextType.TEXT)
        self.assertListEqual(
            [
                bold,
                TextNode("an ", TextType.TEXT),
                TextNode("img", TextType.IMAGE, "https://i.imgur.com/a.png"),
                TextNode(" here", TextType.TEXT),
            ],
            split_nodes_image([bold, node]),
        )

    def test_only_image_no_text_nodes(self):
        node = TextNode("![only](https://i.imgur.com/a.png)", TextType.TEXT)
        self.assertListEqual(
            [TextNode("only", TextType.IMAGE, "https://i.imgur.com/a.png")],
            split_nodes_image([node]),
        )


class TestSplitNodesLink(unittest.TestCase):
    def test_split_links(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        self.assertListEqual(
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube",
                    TextType.LINK,
                    "https://www.youtube.com/@bootdotdev",
                ),
            ],
            split_nodes_link([node]),
        )

    def test_split_link_at_start(self):
        node = TextNode("[first](https://boot.dev) trailing", TextType.TEXT)
        self.assertListEqual(
            [
                TextNode("first", TextType.LINK, "https://boot.dev"),
                TextNode(" trailing", TextType.TEXT),
            ],
            split_nodes_link([node]),
        )

    def test_no_links(self):
        node = TextNode("just plain text", TextType.TEXT)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_images_not_treated_as_links(self):
        node = TextNode("an ![img](https://i.imgur.com/a.png)", TextType.TEXT)
        self.assertListEqual([node], split_nodes_link([node]))

    def test_non_text_untouched(self):
        code = TextNode("code", TextType.CODE)
        node = TextNode("a [link](https://boot.dev) here", TextType.TEXT)
        self.assertListEqual(
            [
                code,
                TextNode("a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
                TextNode(" here", TextType.TEXT),
            ],
            split_nodes_link([code, node]),
        )

    def test_empty_list(self):
        self.assertListEqual([], split_nodes_link([]))
        self.assertListEqual([], split_nodes_image([]))


if __name__ == "__main__":
    unittest.main()
