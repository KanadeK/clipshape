import unittest

from clipshape.windows import _STANDARD_FORMATS


class WindowsNamesTests(unittest.TestCase):
    def test_common_standard_formats_are_named(self):
        self.assertEqual(_STANDARD_FORMATS[1], "CF_TEXT")
        self.assertEqual(_STANDARD_FORMATS[13], "CF_UNICODETEXT")
        self.assertEqual(_STANDARD_FORMATS[15], "CF_HDROP")

