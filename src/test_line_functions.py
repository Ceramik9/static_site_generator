"""Functions test file"""

import unittest
from line_functions import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_nodes_image, split_nodes_link, text_to_textnodes
from textnode import TextNode, TextType

class TestSplitNodesDelimiter(unittest.TestCase):
    def test_bold(self):
        node = TextNode("Interesting *bold text* to test.", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "*", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("Interesting ", TextType.TEXT, None),
            TextNode("bold text", TextType.BOLD, None),
            TextNode(" to test.", TextType.TEXT, None)
        ])

    def test_italic(self):
        node = TextNode("Interesting _italic text_ to test.", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "_", TextType.ITALIC)
        self.assertEqual(new_nodes, [
            TextNode("Interesting ", TextType.TEXT, None),
            TextNode("italic text", TextType.ITALIC, None),
            TextNode(" to test.", TextType.TEXT, None)
        ])

    def test_code(self):
        node = TextNode("Interesting `code text` to test.", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(new_nodes, [
            TextNode("Interesting ", TextType.TEXT, None),
            TextNode("code text", TextType.CODE, None),
            TextNode(" to test.", TextType.TEXT, None)
        ])
    def test_multiple_pairs(self):
        node = TextNode("This is *bold* and this is *bold*", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "*", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("This is ", TextType.TEXT, None),
            TextNode("bold", TextType.BOLD, None),
            TextNode(" and this is ", TextType.TEXT, None),
            TextNode("bold", TextType.BOLD, None)
        ])
    def test_nontext_node(self):
        node = TextNode("bold text", TextType.BOLD)
        new_nodes = split_nodes_delimiter([node], "*", TextType.BOLD)
        self.assertEqual(new_nodes, [
            TextNode("bold text", TextType.BOLD, None)
        ])

    def test_invalid_markup(self):
        node = TextNode("This is *bold and this is *bold*", TextType.TEXT)
        with self.assertRaises(Exception):
            split_nodes_delimiter([node], "*", TextType.BOLD)


""" Tests for functions finding links and images"""

class TestExtractImagesAndLinks(unittest.TestCase):
    def test_extract_markdown_images(self):
        matches = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)")
        self.assertListEqual([("image", "https://i.imgur.com/zjjcJKZ.png")], matches)

    def test_extract_markdown_links(self):
        matches = extract_markdown_links("This is text with a [link](https://www.boot.dev)")
        self.assertEqual(matches, [("link", "https://www.boot.dev")])

    def test_multiple_images(self):
        matches = extract_markdown_images("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and he is one more image of ![cute cat](https://www.i.imgur.com/fudGD2) and some closing text for fun.")
        self.assertEqual(matches, [("image","https://i.imgur.com/zjjcJKZ.png" ),("cute cat","https://www.i.imgur.com/fudGD2")])

    def test_image_exclusion(self):
        matches = extract_markdown_links("This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and he is one more image of [cute cat](https://www.i.imgur.com/fudGD2) and some closing text for fun.")
        self.assertEqual(matches, [("cute cat", "https://www.i.imgur.com/fudGD2")])
    def test_link_exclusion(self):
        matches = extract_markdown_images("This is text with an [image](https://i.imgur.com/zjjcJKZ.png) and he is one more image of ![cute cat](https://www.i.imgur.com/fudGD2) and some closing text for fun.")
        self.assertEqual(matches, [("cute cat", "https://www.i.imgur.com/fudGD2")])

    def test_empty_list(self):
        matches = extract_markdown_images("This is text with an [image](https://i.imgur.com/zjjcJKZ.png) and he is one more image of [cute cat](https://www.i.imgur.com/fudGD2) and some closing text for fun.")
        self.assertEqual(matches, [])

class TestSplitLinksAndImages(unittest.TestCase):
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
                    "second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"
                ),
            ],
            new_nodes,
        )

    def test_split_links(self):
        node = TextNode("This is text with a [link](https://www.google.com) and another [second link](boot.dev) and some more text.", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual(
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://www.google.com"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second link", TextType.LINK, "boot.dev"),
                TextNode(" and some more text.", TextType.TEXT)
            ],
            new_nodes
        )

    def test_non_text_node(self):
        node = TextNode("bold text", TextType.BOLD)
        new_nodes = split_nodes_link([node])
        self.assertEqual(
            [
                TextNode("bold text", TextType.BOLD)
            ],
            new_nodes
        )

    def test_no_links(self):
        node = TextNode("This text doesn't have a link", TextType.TEXT)
        new_nodes = split_nodes_link([node])
        self.assertEqual(
            [
                TextNode("This text doesn't have a link", TextType.TEXT)
            ],
            new_nodes
        )

""""Tests for fuction separating all text types"""

class TestAllSeparatingAllTextTypes(unittest.TestCase):
    def test_all_text_types(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        new_nodes = text_to_textnodes(text)
        self.assertEqual(
            [
                TextNode("This is ", TextType.TEXT, None),
                TextNode("text", TextType.BOLD, None),
                TextNode(" with an ", TextType.TEXT, None),
                TextNode("italic", TextType.ITALIC, None),
                TextNode(" word and a ", TextType.TEXT, None),
                TextNode("code block", TextType.CODE, None),
                TextNode(" and an ", TextType.TEXT, None),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT, None),
                TextNode("link", TextType.LINK, "https://boot.dev")
            ],
            new_nodes
        )

    def test_empty_string(self):
        text = ""
        new_nodes = text_to_textnodes(text)
        self.assertEqual([], new_nodes)


