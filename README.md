# textstats-demo

Small, dependency-free helpers for analysing text.

## Install

```bash
pip install textstats-demo
```

## Usage

```python
from textstats_demo import (
    word_count, char_count, most_common_words, is_palindrome, reading_time_minutes,
)

word_count("Hello, world!")                     # 2
char_count("a b", include_spaces=False)         # 2
most_common_words("a b a c a b", 2)             # [('a', 3), ('b', 2)]
is_palindrome("A man, a plan, a canal: Panama") # True
reading_time_minutes("word " * 400)             # 2.0
```

## Run the tests

```bash
python -m unittest discover -s tests
```

## License

MIT
