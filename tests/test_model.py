import json
import unittest

from clipshape.model import ClipboardFormat, inspect_formats


class FakeBackend:
    def __init__(self, formats):
        self._formats = formats

    def formats(self):
        return self._formats


class ModelTests(unittest.TestCase):
    def test_report_keeps_native_order_and_only_metadata(self):
        report = inspect_formats(
            FakeBackend(
                [
                    ClipboardFormat(13, "CF_UNICODETEXT", 42),
                    ClipboardFormat(49152, "HTML Format", 128),
                ]
            )
        )
        self.assertEqual(report.format_count, 2)
        self.assertEqual([item.name for item in report.formats], ["CF_UNICODETEXT", "HTML Format"])
        payload = json.loads(report.to_json())
        self.assertEqual(payload["schema_version"], 1)
        self.assertNotIn("content", payload)
        self.assertEqual(payload["formats"][1]["size_bytes"], 128)

    def test_empty_clipboard_is_successful_empty_report(self):
        report = inspect_formats(FakeBackend([]))
        self.assertEqual(report.format_count, 0)
        self.assertEqual(report.formats, ())

