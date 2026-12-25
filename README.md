# textkit

A small Python library of text helpers, and the repository where [mjengo](https://github.com/Shei254/mjengo) proves its releases: the
issues here are built by the factory. Python 3.10 or newer.

```python
from textkit.reading import minutes
from textkit.settings import load
from textkit.slugs import slug
from textkit.templates import fill

slug("Hello, World!")   # "hello-world"
slug("A Day at the Museum", max_length=10)   # "a-day-at"
minutes("Hello, World!")   # 1
load("settings.yaml")   # {"name": "textkit"} for a file holding "name: textkit"
fill("Hello $name", {"name": "Ada"})   # "Hello Ada"
```

## Develop it

```
python3 -m pip install -r requirements.txt
python3 -m pytest -q
```
