"""Unit tests for the scoring helpers (no GPU, no models)."""
import unittest

from ttsbench.metrics import cer, normalise_arabic, wer


class NormaliseTests(unittest.TestCase):
    def test_strips_diacritics_and_punctuation(self):
        self.assertEqual(normalise_arabic("كَتَبَ، الوَلَدُ!"), "كتب الولد")

    def test_unifies_alef_and_yaa(self):
        self.assertEqual(normalise_arabic("إلى أن"), "الي ان")


class ScoreTests(unittest.TestCase):
    def test_cer_zero_for_identical_text(self):
        text = "الجو النهاردة حر شوية"
        self.assertEqual(cer(text, text), 0.0)

    def test_cer_counts_substitutions(self):
        self.assertGreater(cer("الجو حر", "الجو بارد"), 0.0)
        self.assertLess(cer("الجو حر", "الجو بارد"), 1.0)

    def test_wer_one_for_empty_hypothesis(self):
        self.assertEqual(wer("الجو حر", ""), 1.0)


if __name__ == "__main__":
    unittest.main()
