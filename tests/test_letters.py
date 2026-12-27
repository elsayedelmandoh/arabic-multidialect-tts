"""The letter-name normaliser: what it rewrites, and what it must leave alone."""
import unittest

from ttsbench.letters import count_expanded, expand_isolated_letters


class ExpandTests(unittest.TestCase):
    def test_spelled_name_becomes_names(self):
        self.assertEqual(
            expand_isolated_letters("الاسم ينكتب: ع، ب، د، ا، ل، ل، ه. صح كذا؟"),
            "الاسم ينكتب: عين، باء، دال، ألف، لام، لام، هاء. صح كذا؟",
        )

    def test_counts_only_isolated_letters(self):
        self.assertEqual(count_expanded("الاسم ينكتب: ع، ب، د، ا، ل، ل، ه. صح كذا؟"), 7)

    def test_leaves_ordinary_text_alone(self):
        line = "المبلغ الإجمالي أربعمئة وخمسين ريال شامل التوصيل."
        self.assertEqual(expand_isolated_letters(line), line)
        self.assertEqual(count_expanded(line), 0)

    def test_does_not_touch_a_word_starting_with_a_letter(self):
        line = "طلبك وصلنا وبنجهزه لك اليوم"
        self.assertEqual(expand_isolated_letters(line), line)


if __name__ == "__main__":
    unittest.main()
