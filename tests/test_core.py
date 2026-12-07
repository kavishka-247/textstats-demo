import unittest

from textstats_demo import (
    char_count,
    is_palindrome,
    most_common_words,
    reading_time_minutes,
    word_count,
)


class TestTextStats(unittest.TestCase):
    def test_word_count(self):
        self.assertEqual(word_count("Hello, world!"), 2)
        self.assertEqual(word_count(""), 0)

    def test_char_count(self):
        self.assertEqual(char_count("a b"), 3)
        self.assertEqual(char_count("a b", include_spaces=False), 2)

    def test_most_common_words(self):
        self.assertEqual(most_common_words("a b a c a b", 2), [("a", 3), ("b", 2)])
        with self.assertRaises(ValueError):
            most_common_words("x", -1)

    def test_is_palindrome(self):
        self.assertTrue(is_palindrome("A man, a plan, a canal: Panama"))
        self.assertFalse(is_palindrome("hello"))

    def test_reading_time(self):
        self.assertEqual(reading_time_minutes("word " * 400), 2.0)
        with self.assertRaises(ValueError):
            reading_time_minutes("x", wpm=0)


if __name__ == "__main__":
    unittest.main()
