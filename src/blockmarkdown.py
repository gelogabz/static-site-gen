from enum import Enum
import re

from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import TextNode, TextType, text_node_to_html_node, text_to_textnodes


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    blocks = markdown.split("\n\n")
    return [block.strip() for block in blocks if block.strip()]


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if re.match(r"^#{1,6} ", block):
        return BlockType.HEADING

    if block.startswith("```") and block.endswith("```"):
        return BlockType.CODE

    if all(line.startswith(">") for line in lines):
        return BlockType.QUOTE

    if all(line.startswith("- ") for line in lines):
        return BlockType.UNORDERED_LIST

    if _is_ordered_list(lines):
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def _is_ordered_list(lines: list[str]) -> bool:
    for expected, line in enumerate(lines, start=1):
        match = re.match(r"^(\d+)\. ", line)
        if not match or int(match.group(1)) != expected:
            return False
    return True


def text_to_children(text: str) -> list[HTMLNode]:
    return [text_node_to_html_node(node) for node in text_to_textnodes(text)]


def extract_title(markdown: str) -> str:
    for line in markdown.split("\n"):
        if line.startswith("# "):
            return line[2:].strip()
    raise ValueError("Markdown document has no h1 header")


def _paragraph_to_html_node(block: str) -> HTMLNode:
    content = block.replace("\n", " ")
    return ParentNode("p", text_to_children(content))


def _heading_to_html_node(block: str) -> HTMLNode:
    level = len(block) - len(block.lstrip("#"))
    content = block[level:].strip()
    return ParentNode(f"h{level}", text_to_children(content))


def _code_to_html_node(block: str) -> HTMLNode:
    content = block.strip("`")
    if content.startswith("\n"):
        content = content[1:]
    code_node = LeafNode(None, content)
    return ParentNode("pre", [ParentNode("code", [code_node])])


def _quote_to_html_node(block: str) -> HTMLNode:
    lines = [line.lstrip(">").strip() for line in block.split("\n")]
    content = " ".join(lines)
    return ParentNode("blockquote", text_to_children(content))


def _unordered_list_to_html_node(block: str) -> HTMLNode:
    items = [
        ParentNode("li", text_to_children(line[2:]))
        for line in block.split("\n")
    ]
    return ParentNode("ul", items)


def _ordered_list_to_html_node(block: str) -> HTMLNode:
    items = [
        ParentNode("li", text_to_children(re.sub(r"^\d+\. ", "", line)))
        for line in block.split("\n")
    ]
    return ParentNode("ol", items)


def markdown_to_html_node(markdown: str) -> HTMLNode:
    block_nodes = []
    for block in markdown_to_blocks(markdown):
        block_type = block_to_block_type(block)
        if block_type == BlockType.PARAGRAPH:
            block_nodes.append(_paragraph_to_html_node(block))
        elif block_type == BlockType.HEADING:
            block_nodes.append(_heading_to_html_node(block))
        elif block_type == BlockType.CODE:
            block_nodes.append(_code_to_html_node(block))
        elif block_type == BlockType.QUOTE:
            block_nodes.append(_quote_to_html_node(block))
        elif block_type == BlockType.UNORDERED_LIST:
            block_nodes.append(_unordered_list_to_html_node(block))
        elif block_type == BlockType.ORDERED_LIST:
            block_nodes.append(_ordered_list_to_html_node(block))
    return ParentNode("div", block_nodes)
