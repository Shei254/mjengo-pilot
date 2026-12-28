# textkit

A small Python library of text helpers, and the repository where [mjengo](https://github.com/Shei254/mjengo) proves its releases: the
issues here are built by the factory. Python 3.10 or newer.

```python
from textkit.counting import most_used
from textkit.excerpts import excerpt
from textkit.posts import fits, post_length
from textkit.reading import minutes
from textkit.settings import load
from textkit.slugs import slug
from textkit.templates import fill
from textkit.words import longest, words

slug("Hello, World!")   # "hello-world"
slug("A Day at the Museum", max_length=10)   # "a-day-at"
minutes("Hello, World!")   # 1
load("settings.yaml")   # {"name": "textkit"} for a file holding "name: textkit"
load("settings.yaml", {"name": "x", "size": 3})   # {"name": "textkit", "size": 3} for the same file
fill("Hello $name", {"name": "Ada"})   # "Hello Ada"
words("Hello, World!")   # ["hello", "world"]
longest("a quick fox")   # "quick"
most_used("b a a")   # ["a", "b"]
excerpt("Hello, big World!", max_words=2)   # "Hello, big…"
post_length("Read https://example.com/a/long/page 👋")   # 31
fits("日" * 141)   # False
```

## Develop it

```
python3 -m pip install -r requirements.txt
python3 -m pytest -q
```
