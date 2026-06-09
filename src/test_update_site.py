import unittest
from update_site import *


class TestUpdateSite(unittest.TestCase):
    def test_extract_title(self):
        md = "# Nice title!"
        extracted_title = extract_title(md)
        self.assertEqual(extracted_title, "Nice title!")

    def test_extract_title_error(self):
        with self.assertRaises(Exception):
            extract_title("Wrong syntax")
