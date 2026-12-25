import re

import pytest
import yaml

from textkit.settings import load


@pytest.mark.parametrize("as_path", [str, lambda path: path])
def test_load(tmp_path, as_path):
    path = tmp_path / "settings.yaml"
    path.write_text("name: textkit\nlimits: {words: 200}\ntags: [a, b]\n")
    assert load(as_path(path)) == {"name": "textkit", "limits": {"words": 200}, "tags": ["a", "b"]}


def test_load_missing_file(tmp_path):
    assert load(tmp_path / "absent.yaml") == {}


@pytest.mark.parametrize("content", ["", " \n", "\t\n", "# comment\n", "\t\n# comment\n", "null", "{}"])
def test_load_empty_file(tmp_path, content):
    path = tmp_path / "settings.yaml"
    path.write_text(content)
    assert load(path) == {}


@pytest.mark.parametrize("content", ["- a", "[]", "false", "0", "text"])
def test_load_not_a_mapping(tmp_path, content):
    path = tmp_path / "settings.yaml"
    path.write_text(content)
    with pytest.raises(ValueError, match=re.escape(str(path))):
        load(path)


@pytest.mark.parametrize("content", ["!!python/object/apply:os.getcwd []", "a: ["])
def test_load_refused_yaml(tmp_path, content):
    path = tmp_path / "settings.yaml"
    path.write_text(content)
    with pytest.raises(yaml.YAMLError):
        load(path)


def test_load_directory(tmp_path):
    with pytest.raises(OSError):
        load(tmp_path)
