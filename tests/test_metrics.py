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


class NumericFormTests(unittest.TestCase):
    def test_number_words_become_digits(self):
        from ttsbench.numeric import numeric_form

        self.assertEqual(numeric_form("أربعمئة وخمسين ريال"), "450ريال")

    def test_digits_survive_and_percent_phrase_maps(self):
        from ttsbench.numeric import numeric_form

        self.assertEqual(numeric_form("خصم 20% على الطلب"), "خصم20%عليالطلب")

    def test_digits_and_words_meet(self):
        from ttsbench.numeric import numeric_form

        self.assertEqual(
            numeric_form("المبلغ 450 ريال شامل التوصيل"),
            numeric_form("المبلغ أربعمئة وخمسين ريال شامل التوصيل"),
        )

    def test_conjunctive_waw_and_percent_phrase(self):
        from ttsbench.numeric import numeric_form

        self.assertEqual(numeric_form("خصم عشرين بالمية"), "خصم20%")
        self.assertEqual(numeric_form("خصم 20%"), "خصم20%")
