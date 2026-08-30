import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout

from clipshape.cli import main
from clipshape.model import ClipboardFormat
from clipshape.windows import ClipboardError


class FakeBackend:
    def formats(self):
        return [ClipboardFormat(13, "CF_UNICODETEXT", 42)]


class BrokenBackend:
    def formats(self):
        raise ClipboardError("clipboard is locked")


class CliTests(unittest.TestCase):
    def test_text_output_is_content_free(self):
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            code = main([], backend=FakeBackend())
        self.assertEqual(code, 0)
        self.assertIn("CF_UNICODETEXT", stdout.getvalue())
        self.assertNotIn("secret", stdout.getvalue().lower())

    def test_json_output_is_machine_readable(self):
        stdout = io.StringIO()
        with redirect_stdout(stdout):
            code = main(["--json"], backend=FakeBackend())
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(stdout.getvalue())["format_count"], 1)

    def test_backend_error_is_stderr_and_exit_two(self):
        stdout = io.StringIO()
        stderr = io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = main([], backend=BrokenBackend())
        self.assertEqual(code, 2)
        self.assertEqual(stdout.getvalue(), "")
        self.assertIn("clipboard is locked", stderr.getvalue())

