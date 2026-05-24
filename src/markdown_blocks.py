from enum import Enum

from htmlnode import HTMLNode, ParentNode, LeafNode
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType
from text_node_to_html_node import text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    ORDERED_LIST = "ordered_list"
    UNORDERED_LIST = "unordered_list"


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    filtered_blocks = []
    for block in blocks:
        if block == "":
            continue
        block = block.strip()
        filtered_blocks.append(block)
    return filtered_blocks


def block_to_block_type(block):
    lines = block.split("\n")

    if block.startswith(("# ", "## ", "### ", "#### ", "##### ", "###### ")):
        return BlockType.HEADING
    if len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```"):
        return BlockType.CODE
    if block.startswith(">"):
        for line in lines:
            if not line.startswith(">"):
                return BlockType.PARAGRAPH
        return BlockType.QUOTE
    if block.startswith("- "):
        for line in lines:
            if not line.startswith("- "):
                return BlockType.PARAGRAPH
        return BlockType.UNORDERED_LIST
    if block.startswith("1. "):
        i = 1
        for line in lines:
            if not line.startswith(f"{i}. "):
                return BlockType.PARAGRAPH
            i += 1
        return BlockType.ORDERED_LIST
    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown):
    blocks = markdown_to_blocks(markdown)

    children = []

    for block in blocks:
        block_type = block_to_block_type(block)

        # HEADING
        if block_type == BlockType.HEADING:
            level = len(block.split(" ")[0])  # ### => 3
            text = block[level + 1:]
            text_nodes = text_to_textnodes(text)
            html_children = [text_node_to_html_node(n) for n in text_nodes]

            children.append(ParentNode(f"h{level}", html_children))

        # PARAGRAPH
        elif block_type == BlockType.PARAGRAPH:
            text_nodes = text_to_textnodes(block.replace("\n", " "))
            html_children = [text_node_to_html_node(n) for n in text_nodes]

            children.append(ParentNode("p", html_children))

        # CODE
        elif block_type == BlockType.CODE:
            lines = block.split("\n")
            code_text = "\n".join(lines[1:-1]) + "\n"

            code_node = TextNode(code_text, TextType.TEXT)
            html_children = [text_node_to_html_node(code_node)]

            code = ParentNode("code", html_children)
            pre = ParentNode("pre", [code])

            children.append(pre)

        # QUOTE
        elif block_type == BlockType.QUOTE:
            lines = [line.lstrip("> ").strip() for line in block.split("\n")]
            text = " ".join(lines)

            text_nodes = text_to_textnodes(text)
            html_children = [text_node_to_html_node(n) for n in text_nodes]

            children.append(ParentNode("blockquote", html_children))

        # UNORDERED LIST
        elif block_type == BlockType.UNORDERED_LIST:
            items = []
            for line in block.split("\n"):
                item_text = line[2:]  # remove "- "
                text_nodes = text_to_textnodes(item_text)
                html_children = [text_node_to_html_node(n) for n in text_nodes]
                items.append(ParentNode("li", html_children))

            children.append(ParentNode("ul", items))

        # ORDERED LIST
        elif block_type == BlockType.ORDERED_LIST:
            items = []
            for line in block.split("\n"):
                item_text = line.split(". ", 1)[1]
                text_nodes = text_to_textnodes(item_text)
                html_children = [text_node_to_html_node(n) for n in text_nodes]
                items.append(ParentNode("li", html_children))

            children.append(ParentNode("ol", items))

    return ParentNode("div", children)

def extract_title(markdown):
    blocks = markdown_to_blocks(markdown)

    for block in blocks:
        if block.startswith("# "):
            return block[2:].strip()

    raise Exception("No H1 header found")