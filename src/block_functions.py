"""Module with with functions for text blocks"""

from enum import Enum


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered_list"
    ORDERED_LIST = "ordered_list"


def markdown_to_blocks(markdown: str) -> list[str]:
    """Takes multiple blocks of markdown and returns a list with each block separated"""
    text_blocks = markdown.split("\n\n")
    cleaned_text_blocks = []
    for block in text_blocks:
        stripped = block.strip()
        if stripped != "":
            cleaned_text_blocks.append(stripped)
    return cleaned_text_blocks


"""Below functions are used to identify the BlockType in markdown string"""

def block_is_ordered_list(block: str) -> bool:
    block_lines = block.split("\n")
    num = 1
    for line in block_lines:
        if line.startswith(f"{num}. "):
            num += 1
            continue
        else:
            return False
    return True

def block_is_unordered_list(block: str) -> bool:
    block_lines = block.split("\n")
    for line in block_lines:
        if line.startswith("- "):
            continue
        else:
            return False
    return True

def block_is_quote(block: str) -> bool:
    block_lines = block.split("\n")
    for line in block_lines:
        if line.startswith(">"):
            continue
        else:
            return False
    return True

def block_is_code(block: str) -> bool:
    lines = block.split("\n")
    return len(lines) > 1 and lines[0].startswith("```") and lines[-1].startswith("```")

def block_is_heading(block: str) -> bool:
    headings = ["# ", "## ", "### ", "#### ", "##### ", "###### "]
    for heading in headings:
        if block.startswith(heading):
            return True
    return False

def block_to_block_type(markdown_block: str) -> BlockType:
    if block_is_heading(markdown_block):
        return BlockType.HEADING
    elif block_is_code(markdown_block):
        return BlockType.CODE
    elif block_is_quote(markdown_block):
        return BlockType.QUOTE
    elif block_is_unordered_list(markdown_block):
        return BlockType.UNORDERED_LIST
    elif block_is_ordered_list(markdown_block):
        return BlockType.ORDERED_LIST
    else:
        return BlockType.PARAGRAPH



