import unittest

from textnode import TextNode, TextType
from text_node_to_html_node import text_node_to_html_node


class TestNode(unittest.TestCase):

    def test_basic_types(self):
        cases = [
            (TextType.TEXT, None),
            (TextType.BOLD, "b"),
            (TextType.ITALIC, "i"),
            (TextType.CODE, "code"),
        ]

        for text_type, expected_tag in cases:
            node = TextNode("sample text", text_type)
            html_node = text_node_to_html_node(node)

            self.assertEqual(html_node.tag, expected_tag)
            self.assertEqual(html_node.value, "sample text")

    def test_link(self):
        node = TextNode(
            "Click me",
            TextType.LINK,
            "https://www.boot.dev/"
        )
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "a")
        self.assertEqual(html_node.value, "Click me")
        self.assertEqual(html_node.props["href"], "https://www.boot.dev/")

    def test_image(self):
        node = TextNode(
            "alt text",
            TextType.IMAGE,
            "image.png"
        )
        html_node = text_node_to_html_node(node)

        self.assertEqual(html_node.tag, "img")
        self.assertEqual(html_node.value, "")
        self.assertEqual(html_node.props["src"], "image.png")
        self.assertEqual(html_node.props["alt"], "alt text")


if __name__ == "__main__":
    unittest.main()