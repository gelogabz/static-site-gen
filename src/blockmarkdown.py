from enum import Enum
import re

from htmlnode import HTMLNode, LeafNode, ParentNode
from textnode import text_node_to_html_node, text_to_textnodes


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


_HEADING = re.compile(r"^#{1,6} ")


def markdown_to_blocks(markdown: str) -> list[str]:
    """Split on blank lines, but keep fenced code blocks intact."""
    blocks = []
    current = []
    fence_length = 0

    for line in markdown.split("\n"):
        stripped = line.strip()

        if fence_length > 0:
            if stripped and set(stripped) == {"`"} and len(stripped) >= fence_length:
                fence_length = 0
        elif not current:
            if stripped.startswith("```"):
                fence_length = len(stripped) - len(stripped.lstrip("`"))
        elif _HEADING.match(current[0]) or _HEADING.match(line):
            # A heading is a one-line block even without a blank line around it.
            blocks.append("\n".join(current).strip())
            current = []

        if stripped == "" and fence_length == 0:
            if current:
                blocks.append("\n".join(current).strip())
                current = []
            continue

        current.append(line)

    if current:
        blocks.append("\n".join(current).strip())

    return [block for block in blocks if block]


def block_to_block_type(block: str) -> BlockType:
    lines = block.split("\n")

    if _HEADING.match(block):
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
    in_fence = False
    for line in markdown.split("\n"):
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if not in_fence and line.startswith("# "):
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
    lines = block.split("\n")
    content = "\n".join(lines[1:-1])
    if len(lines) > 2:
        content += "\n"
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


_BLOCK_CONVERTERS = {
    BlockType.PARAGRAPH: _paragraph_to_html_node,
    BlockType.HEADING: _heading_to_html_node,
    BlockType.CODE: _code_to_html_node,
    BlockType.QUOTE: _quote_to_html_node,
    BlockType.UNORDERED_LIST: _unordered_list_to_html_node,
    BlockType.ORDERED_LIST: _ordered_list_to_html_node,
}


def markdown_to_html_node(markdown: str) -> HTMLNode:
    block_nodes = [
        _BLOCK_CONVERTERS[block_to_block_type(block)](block)
        for block in markdown_to_blocks(markdown)
    ]
    return ParentNode("div", block_nodes)
