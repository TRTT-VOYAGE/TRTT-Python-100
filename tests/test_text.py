import unittest

from trtt_python_100 import normalize_text, require_non_empty_text


class NormalizeTextTests(unittest.TestCase):
    def test_trims_and_collapses_horizontal_whitespace(self):
        self.assertEqual(normalize_text("  TRTT   Voyage\tOS  "), "TRTT Voyage OS")

    def test_preserves_line_breaks_and_normalizes_windows_endings(self):
        self.assertEqual(normalize_text(" first  line\r\n second\rthird "), "first line\nsecond\nthird")

    def test_normalizes_unicode_to_nfc(self):
        self.assertEqual(normalize_text("Cafe\u0301"), "Café")

    def test_rejects_non_string_input(self):
        with self.assertRaises(TypeError):
            normalize_text(None)  # type: ignore[arg-type]

    def test_required_text_returns_normalized_value(self):
        self.assertEqual(require_non_empty_text("  hello   world "), "hello world")

    def test_required_text_rejects_blank_input(self):
        with self.assertRaises(ValueError):
            require_non_empty_text(" \t\n ")


if __name__ == "__main__":
    unittest.main()
