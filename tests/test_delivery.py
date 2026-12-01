"""Delivery classification for background typing (issue #22); runs on any platform."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from agy_computer_use.delivery import classify_delivery


class ClassifyDeliveryTests(unittest.TestCase):
    def test_text_appended_is_verified(self):
        self.assertEqual(classify_delivery("", "hello", "hello"), "verified")
        self.assertEqual(classify_delivery("abc", "abchello", "hello"), "verified")

    def test_unchanged_control_is_not_delivered(self):
        self.assertEqual(classify_delivery("", "", "hello"), "not_delivered")
        self.assertEqual(classify_delivery("abc", "abc", "hello"), "not_delivered")

    def test_unreadable_control_is_unverified(self):
        self.assertEqual(classify_delivery(None, "x", "x"), "unverified")
        self.assertEqual(classify_delivery("x", None, "x"), "unverified")

    def test_line_endings_are_normalised(self):
        self.assertEqual(classify_delivery("", "a\r\nb", "a\nb"), "verified")

    def test_change_without_typed_text_is_not_delivered(self):
        self.assertEqual(classify_delivery("abc", "abcXYZ", "hello"), "not_delivered")

    def test_long_text_checks_the_tail(self):
        text = "x" * 100 + "END OF THE TEXT WRITTEN"
        self.assertEqual(classify_delivery("", text, text), "verified")

    def test_empty_text_is_trivially_verified(self):
        self.assertEqual(classify_delivery("abc", "abc", ""), "verified")


if __name__ == "__main__":
    unittest.main()
