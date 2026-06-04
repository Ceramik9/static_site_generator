from textnode import TextNode, TextType

def main():
    node = TextNode("foo", TextType.BOLD, "https://boot.dev")
    print(node)


main()
