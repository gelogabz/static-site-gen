import re
from enum import Enum

from htmlnode import LeafNode


class TextType(Enum):
    TEXT = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"


class TextNode:
    def __init__(self, text, text_type, url=None):
        self.text = text
        self.text_type = text_type
        self.url = url

    def __eq__(self, other):
        return (
            self.text == other.text
            and self.text_type == other.text_type
            and self.url == other.url
        )

    def __repr__(self):
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"


def text_node_to_html_node(text_node: TextNode) -> LeafNode:
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, text_node.text)
    if text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)
    if text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    if text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)
    if text_node.text_type == TextType.LINK:
        return LeafNode("a", text_node.text, {"href": text_node.url})
    if text_node.text_type == TextType.IMAGE:
        return LeafNode("img", "", {"src": text_node.url, "alt": text_node.text})
    raise ValueError(f"Unsupported text type: {text_node.text_type}")


def _split_on_delimiter(text: str, delimiter: str) -> list[str]:
    if delimiter == "_":
        # Only underscores at word edges mark emphasis; snake_case stays literal.
        return re.split(r"_(?!\w)|(?<!\w)_", text)
    return text.split(delimiter)


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        parts = _split_on_delimiter(old_node.text, delimiter)
        if len(parts) % 2 == 0:
            raise ValueError(
                f"Invalid markdown: unmatched delimiter {delimiter!r} in {old_node.text!r}"
            )

        for i, part in enumerate(parts):
            if part == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(part, TextType.TEXT))
            else:
                new_nodes.append(TextNode(part, text_type))

    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    return re.findall(r"!\[([^\[\]]*)\]\(((?:[^()]|\([^()]*\))*)\)", text)


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(((?:[^()]|\([^()]*\))*)\)", text)


def _split_nodes_on(
    old_nodes: list[TextNode],
    extractor,
    text_type: TextType,
    marker_format,
) -> list[TextNode]:
    new_nodes = []
    for old_node in old_nodes:
        if old_node.text_type != TextType.TEXT:
            new_nodes.append(old_node)
            continue

        matches = extractor(old_node.text)
        if not matches:
            new_nodes.append(old_node)
            continue

        remaining = old_node.text
        for label, url in matches:
            before, remaining = remaining.split(marker_format(label, url), 1)
            if before:
                new_nodes.append(TextNode(before, TextType.TEXT))
            new_nodes.append(TextNode(label, text_type, url))

        if remaining:
            new_nodes.append(TextNode(remaining, TextType.TEXT))

    return new_nodes


def _image_marker(label: str, url: str) -> str:
    return f"![{label}]({url})"


def _link_marker(label: str, url: str) -> str:
    return f"[{label}]({url})"


def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    return _split_nodes_on(
        old_nodes, extract_markdown_images, TextType.IMAGE, _image_marker
    )


def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    return _split_nodes_on(
        old_nodes, extract_markdown_links, TextType.LINK, _link_marker
    )


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    # Code first: underscores inside a code span would otherwise be read as italics.
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes
