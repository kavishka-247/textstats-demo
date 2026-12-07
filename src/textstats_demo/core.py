"""Core text-analysis functions."""

from __future__ import annotations

import re
from collections import Counter

_WORD_RE = re.compile(r"[A-Za-z0-9']+")


def _words(text: str) -> list[str]:
    return [w.lower() for w in _WORD_RE.findall(text)]


def word_count(text: str) -> int:
    """Return the number of words in ``text``.

    >>> word_count("Hello, world!")
    2
    """
    return len(_words(text))


def char_count(text: str, include_spaces: bool = True) -> int:
    """Return the number of characters in ``text``.

    >>> char_count("a b", include_spaces=False)
    2
    """
    if include_spaces:
        return len(text)
    return sum(1 for c in text if not c.isspace())


def most_common_words(text: str, n: int = 3) -> list[tuple[str, int]]:
    """Return the ``n`` most frequent words as ``(word, count)`` pairs.

    >>> most_common_words("a b a c a b", 2)
    [('a', 3), ('b', 2)]
    """
    if n < 0:
        raise ValueError("n must be non-negative")
    return Counter(_words(text)).most_common(n)


def is_palindrome(text: str) -> bool:
    """Return True if ``text`` reads the same forwards and backwards.

    Case, spaces and punctuation are ignored.

    >>> is_palindrome("A man, a plan, a canal: Panama")
    True
    """
    cleaned = [c.lower() for c in text if c.isalnum()]
    return cleaned == cleaned[::-1]


def reading_time_minutes(text: str, wpm: int = 200) -> float:
    """Estimate reading time in minutes at ``wpm`` words per minute.

    >>> reading_time_minutes("word " * 400)
    2.0
    """
    if wpm <= 0:
        raise ValueError("wpm must be positive")
    return round(word_count(text) / wpm, 2)
