import os
import unittest
from unittest.mock import patch
from textstat import inspect_text


class TextTests(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(inspect_text("")["lines"], 0)

    def test_unicode(self):
        self.assertEqual(inspect_text("Кира  Свитенко\r\nGit\n")["words"], 3)

    @patch.dict(os.environ, {"SHOW_CHARS": "1"})
    def test_flag(self):
        self.assertEqual(inspect_text("ёж")["characters"], 2)
