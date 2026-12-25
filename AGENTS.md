# textkit

A library of small text helpers for other Python programs.

- One module per topic in `textkit/`, with its tests in `tests/test_<module>.py`. A new topic gets a new module.
- Every public function has type hints, a one-line docstring and an example in `README.md`.
- Python 3.10 or newer. `python3 -m pytest -q` runs every test.
- What a function returns for a given text is a promise to its callers. Changing it needs the author's word on the new behaviour.
