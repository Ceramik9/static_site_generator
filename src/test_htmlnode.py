"""
HTMLNode module test file
Object attributes:
- tag=None: str | None
- value=None: str | None
- children=None: list | None
- **props
"""

import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode, text_node_to_html_node, markdown_to_html_node
from textnode import TextType, TextNode

class TestHTMLNode(unittest.TestCase):

    def test_empty(self):
        """Test for HTMLNode object creation with no attributes specified"""
        node = HTMLNode()
        self.assertEqual(node.tag, None)
        self.assertEqual(node.value, None)
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, None)

    def test_value(self):
        """Test for HTMLNode object creation with value"""
        keywords = {"href": "https://google.com", "target": "_blank"}
        node = HTMLNode("p", "This is value text", None, keywords)
        self.assertEqual(node.tag, "p")
        self.assertEqual(node.value, "This is value text")
        self.assertEqual(node.children, None)
        self.assertEqual(node.props, {"href": "https://google.com", "target": "_blank"})

    def test_children(self):
        """Test for HTMLNode object creation with children"""
        node1 = HTMLNode()
        node2 = HTMLNode()
        children_list = [node1, node2]
        node = HTMLNode("h1", None, children_list)
        self.assertEqual(node.tag, "h1")
        self.assertEqual(node.value, None)
        self.assertEqual(node.children, children_list)
        self.assertEqual(node.props, None)

    def test_props_to_html(self):
        """Test for prompts_to_html method"""
        keywords = {"href": "https://www.google.com", "target": "_blank"}
        node = HTMLNode("p", "This is value text", None, keywords)
        self.assertEqual(node.props_to_html(), ' href="https://www.google.com" target="_blank"')

"""
Test LeafNode to HTML
Object attributes:
- tag: str | None
- value: str
- **props
"""
class TestLeafNode(unittest.TestCase):
    def test_leaf_to_html_p(self):
        """Test to_html() method with tag and value"""
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_error(self):
        """Test to_html() method with a link"""
        keywords = {"href": "https://www.google.com"}
        node = LeafNode("a", "Hello world!", keywords)
        self.assertEqual(node.to_html(), '<a href="https://www.google.com">Hello world!</a>')

"""
Test ParentNode to HTML
- tag: str
- children: list
- **props
"""
class TestParentNode(unittest.TestCase):
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")

    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
    )

class TestTextToHTML(unittest.TestCase):
    def test_text_to_html(self):
        """Test TextNode to HTMLNode"""
        node = TextNode("This is a text node", TextType.TEXT)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, None)
        self.assertEqual(html_node.value, "This is a text node")
    
    def test_bold_text_to_html(self):
        node = TextNode("This is bold text node", TextType.BOLD)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "b")
        self.assertEqual(html_node.value, "This is bold text node")

    def test_code_text_to_html(self):
        node = TextNode("This is code text node", TextType.CODE)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "code")
        self.assertEqual(html_node.value, "This is code text node")

    def test_link_to_html(self):
        url = "https://www.google.com"
        node = TextNode("Google.com", TextType.LINK, url)
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Google.com")
        link = {"href": "https://www.google.com"}
        self.assertEqual(html_node.props, link)

    def test_image_to_html_node(self):
        node= TextNode("Alt text", TextType.IMAGE, "image location")
        html_node = text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        image = {"src": "image location", "alt": "Alt text"}
        self.assertEqual(html_node.props, image)

"""Test HTMLNode tree creatorn"""

class HTMLNodeTree(unittest.TestCase):
    def test_paragraphs(self):
        md = """
This is **bolded** paragraph
text in a p
tag here

This is another paragraph with _italic_ text and `code` here

"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
        "<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
    )

    def test_codeblock(self):
        md = """
```
This is text that _should_ remain
the **same** even with inline stuff
```
"""

        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
        "<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
    )

    def test_quotes(self):
        md = """
> Line one
> Line two
> Line three and some more _italic text_ for fun
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,"""<div><blockquote>Line one\nLine two\nLine three and some more <i>italic text</i> for fun</blockquote></div>"""
        )

    def test_headings(self):
        md_1 = "# Title **1** of the Document"
        node_1 = markdown_to_html_node(md_1)
        html_1 = node_1.to_html()
        md_2 = "###### Title **6** of the Document"
        node_2 = markdown_to_html_node(md_2)
        html_2 = node_2.to_html()
        self.assertEqual(
            html_1,
            "<div><h1>Title <b>1</b> of the Document</h1></div>"
        )
        self.assertEqual(
            html_2,
            "<div><h6>Title <b>6</b> of the Document</h6></div>"
        )

    def test_unordered_lists(self):
        md = """
- Item one is **bold**
- Item two is _italic_
- Item three is plain
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ul><li>Item one is <b>bold</b></li><li>Item two is <i>italic</i></li><li>Item three is plain</li></ul></div>"
        )

    def test_oredered_lists(self):
        md = """
1. Item one
2. Item two
3. Item three
4. Item four
5. Item five
6. Item six
7. Item seven
8. Item eight
9. Item nine
10. Item ten
"""
        node = markdown_to_html_node(md)
        html = node.to_html()
        self.assertEqual(
            html,
            "<div><ol><li>Item one</li><li>Item two</li><li>Item three</li><li>Item four</li><li>Item five</li><li>Item six</li><li>Item seven</li><li>Item eight</li><li>Item nine</li><li>Item ten</li></ol></div>"
        )


    if __name__ == "__main__":
        unittest.main()
