import unittest

from textnode import TextNode, TextType, text_to_textnodes


class TestTextToTextNodes(unittest.TestCase):
    def test_full_example(self):
        text = (
            "This is **text** with an _italic_ word and a `code block` and an "
            "![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a "
            "[link](https://boot.dev)"
        )
        self.assertListEqual(
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode(
                    "obi wan image",
                    TextType.IMAGE,
                    "https://i.imgur.com/fJRm4Vk.jpeg",
                ),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            text_to_textnodes(text),
        )

    def test_plain_text(self):
        self.assertListEqual(
            [TextNode("just plain text", TextType.TEXT)],
            text_to_textnodes("just plain text"),
        )

    def test_bold_and_italic(self):
        self.assertListEqual(
            [
                TextNode("a ", TextType.TEXT),
                TextNode("bold", TextType.BOLD),
                TextNode(" and ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
            ],
            text_to_textnodes("a **bold** and _italic_"),
        )

    def test_link_only(self):
        self.assertListEqual(
            [TextNode("boot", TextType.LINK, "https://boot.dev")],
            text_to_textnodes("[boot](https://boot.dev)"),
        )

    def test_image_before_link(self):
        self.assertListEqual(
            [
                TextNode("img", TextType.IMAGE, "https://i.imgur.com/a.png"),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ],
            text_to_textnodes(
                "![img](https://i.imgur.com/a.png)[link](https://boot.dev)"
            ),
        )


if __name__ == "__main__":
    unittest.main()
