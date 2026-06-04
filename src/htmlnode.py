from textnode import TextType, TextNode
from block_functions import BlockType, markdown_to_blocks, block_to_block_type
from line_functions import text_to_textnodes

class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self):
        text = ""
        if not self.props:
            return text
        for key, value in self.props.items():
            text += f' {key}="{value}"'
        return text

    def __repr__(self):
        return f"HTMLNode({self.tag}, {self.value}, {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag, value, props=None):
        super().__init__(tag, value, None, props)

    def to_html(self):
        if self.value is None:
            raise ValueError("Class object missing attribute: value")
        if self.tag is None:
            return self.value
        if self.props:
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
        return f"<{self.tag}>{self.value}</{self.tag}>"

    def __repr__(self):
        return f"LeafNode({self.tag}, {self.value}, {self.props})"


class ParentNode(HTMLNode):
    def __init__(self, tag, children, props=None):
        super().__init__(tag, None, children, props)

    def to_html(self):
        if self.tag is None:
            raise ValueError("Class object missing attribute: tag")
        if self.children is None:
            raise ValueError("Class object missing attribute: children")
        children_html = ""
        for child in self.children:
            children_html += child.to_html()
        return f"<{self.tag}{self.props_to_html()}>{children_html}</{self.tag}>"


def text_node_to_html_node(text_node):
    """Converts TextNode class to LeafNode(HTMLNode) class"""
    if text_node.text_type == TextType.TEXT:
        return LeafNode(None, text_node.text)
    if text_node.text_type == TextType.BOLD:
        return LeafNode("b", text_node.text)
    if text_node.text_type == TextType.ITALIC:
        return LeafNode("i", text_node.text)
    if text_node.text_type == TextType.CODE:
        return LeafNode("code", text_node.text)
    if text_node.text_type == TextType.LINK:
        link = {"href": text_node.url}
        return LeafNode("a", text_node.text, link)
    if text_node.text_type == TextType.IMAGE:
        link = {"src": text_node.url, "alt": text_node.text}
        return LeafNode("img","", link)


"""Create LeafNodes"""

def create_leaf_nodes(block: str) -> list[LeafNode]:
    list_of_leaf_nodes = []
    list_of_text_nodes = text_to_textnodes(block)
    for text_node in list_of_text_nodes:
        list_of_leaf_nodes.append(text_node_to_html_node(text_node))
    return list_of_leaf_nodes


"""Create ParentNodes"""

def get_heading(block: str) -> tuple(str, int):
    """Helper function for headings"""
    headings = ["# ", "## ", "### ", "#### ", "##### ", "###### "]
    if block.startswith(headings[0]):
        return ("h1", 2)
    if block.startswith(headings[1]):
        return ("h2", 3)
    if block.startswith(headings[2]):
        return ("h3", 4)
    if block.startswith(headings[3]):
        return ("h4", 5)
    if block.startswith(headings[4]):
        return ("h5", 6)
    if block.startswith(headings[5]):
        return ("h6", 7)

def create_node_tree(block: str) -> ParentNode:
    block_type = block_to_block_type(block)
    
    if block_type == BlockType.HEADING:
        html_heading, md_heading = get_heading(block)
        clean_text = block[md_heading:]
        children = create_leaf_nodes(clean_text)
        return ParentNode(html_heading, children)

    if block_type == BlockType.CODE:
        clean_text = block[3:-3]
        code_node = LeafNode("code", clean_text.lstrip("\n"))
        pre_node = ParentNode("pre", [code_node])
        return pre_node

    if block_type == BlockType.QUOTE:
        clean_lines = []
        dirty_lines = block.split("\n")
        for line in dirty_lines:
            clean_lines.append(line[1:].lstrip(" "))
        clean_text = "\n".join(clean_lines)
        return ParentNode("blockquote", create_leaf_nodes(clean_text))

    if block_type == BlockType.UNORDERED_LIST:
        clean_lines = list(map(lambda x: x[2:], block.split("\n")))
        li_nodes = []
        for line in clean_lines:
            new_node = ParentNode("li", create_leaf_nodes(line))
            li_nodes.append(new_node)
        return ParentNode("ul", li_nodes)

    if block_type == BlockType.ORDERED_LIST:
        clean_lines = list(map(lambda x: x.split(". ")[1], block.split("\n")))
        li_nodes = []
        for line in clean_lines:
            new_node = ParentNode("li", create_leaf_nodes(line))
            li_nodes.append(new_node)
        return ParentNode("ol", li_nodes)

    if block_type == BlockType.PARAGRAPH:
        dirty_lines = block.split("\n")
        clean_text = " ".join(dirty_lines)
        return ParentNode("p", create_leaf_nodes(clean_text))


"""Create the root ParentNode"""

def markdown_to_html_node(markdown_text: str) -> HTMLNode:
    markdown_blocks = markdown_to_blocks(markdown_text)
    list_of_blocks = []
    for block in markdown_blocks:
        list_of_blocks.append(create_node_tree(block))
    return ParentNode("div", list_of_blocks)


