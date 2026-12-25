# textkit

A small Python library of text helpers, and the repository where [mjengo](https://github.com/Shei254/mjengo) proves its releases: the
issues here are built by the factory. Python 3.10 or newer.

```python
from textkit.reading import minutes
from textkit.slugs import slug

slug("Hello, World!")   # "hello-world"
minutes("Hello, World!")   # 1
```

## Develop it

```
python3 -m pip install -r requirements.txt
python3 -m pytest -q
```
