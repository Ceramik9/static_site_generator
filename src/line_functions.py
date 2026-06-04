"""Functions separating markdown from regular text"""


import re
from textnode import TextNode, TextType


def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
    """Seperate bold, italic or code text"""
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        list_of_strings = node.text.split(delimiter)
        if len(list_of_strings) % 2 == 0:
            raise Exception("Error: invalid markup!")
        for i in range(0, len(list_of_strings)):
            if list_of_strings[i] == "":
                continue
            if i % 2 == 0:
                new_nodes.append(TextNode(list_of_strings[i], TextType.TEXT))
            else:
                new_nodes.append(TextNode(list_of_strings[i], text_type))
    return new_nodes


"""Links and Images"""


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    """Finds image links in text"""
    return re.findall(r"!\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
    """Separate images in text"""
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        images = extract_markdown_images(node.text)
        num_images = len(images)
        if num_images == 0:
            new_nodes.append(node)
            continue
        image_index = 0
        list_of_strings = node.text.split(f"![{images[image_index][0]}]({images[image_index][1]})", 1)
        new_text = ""
        while num_images > 0:
            if new_text != "":
                list_of_strings = new_text.split(f"![{images[image_index][0]}]({images[image_index][1]})", 1)
            current_text = list_of_strings[0]
            current_image = images[image_index]
            if current_text != "":
                new_nodes.append(TextNode(current_text, TextType.TEXT))
            new_nodes.append(TextNode(current_image[0], TextType.IMAGE, current_image[1]))
            image_index += 1
            num_images -= 1
            new_text = list_of_strings[1]
        if new_text != "":
            new_nodes.append(TextNode(new_text, TextType.TEXT))
    return new_nodes

def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    """Finds links in text"""
    return re.findall(r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)", text)

def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
    """Separate links in text"""
    new_nodes = []
    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        links = extract_markdown_links(node.text)
        num_links = len(links)
        if num_links == 0:
            new_nodes.append(node)
            continue
        link_index = 0
        list_of_strings = node.text.split(f"[{links[link_index][0]}]({links[link_index][1]})", 1)
        new_text = ""
        while num_links > 0:
            if new_text != "":
                list_of_strings = new_text.split(f"[{links[link_index][0]}]({links[link_index][1]})", 1)
            current_text = list_of_strings[0]
            current_link = links[link_index]
            if current_text != "":
                new_nodes.append(TextNode(current_text, TextType.TEXT))
            new_nodes.append(TextNode(current_link[0], TextType.LINK, current_link[1]))
            link_index += 1
            num_links -= 1
            new_text = list_of_strings[1]
        if new_text != "":
            new_nodes.append(TextNode(new_text, TextType.TEXT))
    return new_nodes


"""Function separating all text types"""


def text_to_textnodes(text: str) -> list[TextNode]:
    nodes = [TextNode(text, TextType.TEXT)]
    nodes = split_nodes_delimiter(nodes, "**", TextType.BOLD)
    nodes = split_nodes_delimiter(nodes, "_", TextType.ITALIC)
    nodes = split_nodes_delimiter(nodes, "`", TextType.CODE)
    nodes = split_nodes_image(nodes)
    nodes = split_nodes_link(nodes)
    return nodes


