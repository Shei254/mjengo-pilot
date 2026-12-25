"""Read a program's settings from a YAML file."""

import os

import yaml


def load(path: str | os.PathLike[str]) -> dict:
    """The top-level values of the YAML file at path."""
    try:
        with open(path, "rb") as file:
            content = file.read()
    except FileNotFoundError:
        return {}
    try:
        values = yaml.safe_load(content)
    except yaml.scanner.ScannerError:
        # PyYAML rejects tabs even in a file that holds nothing but blank lines and comments.
        if any(line.strip()[:1] not in (b"", b"#") for line in content.splitlines()):
            raise
        return {}
    if values is None:
        return {}
    if not isinstance(values, dict):
        raise ValueError(f"the top level of {os.fspath(path)} is not a mapping")
    return values
