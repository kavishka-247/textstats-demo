"""textstats_demo: small, dependency-free helpers for analysing text."""

from .core import (
    char_count,
    is_palindrome,
    most_common_words,
    reading_time_minutes,
    word_count,
)

__all__ = [
    "char_count",
    "is_palindrome",
    "most_common_words",
    "reading_time_minutes",
    "word_count",
]

__version__ = "0.1.0"
