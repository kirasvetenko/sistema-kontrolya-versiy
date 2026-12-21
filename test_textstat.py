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

class CommandTests(unittest.TestCase):
    def invoke(self, data):
        import io
        import runpy
        import contextlib
        output = io.StringIO()
        with patch("sys.argv", ["textstat", "-"]), patch("sys.stdin") as stream:
            stream.buffer.read.return_value = data
            with contextlib.redirect_stdout(output), contextlib.redirect_stderr(io.StringIO()):
                runpy.run_module("textstat", run_name="__main__")
        return output.getvalue()

    def test_bom(self):
        import json
        self.assertEqual(json.loads(self.invoke(b"\xef\xbb\xbf"))["words"], 0)

    def test_invalid_utf8(self):
        with self.assertRaises(SystemExit) as exc:
            self.invoke(b"\xff")
        self.assertEqual(exc.exception.code, 2)
