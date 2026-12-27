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


@pytest.mark.parametrize(
    "content, defaults, expected",
    [
        ("name: textkit", {"name": "x", "size": 3}, {"name": "textkit", "size": 3}),
        ("limits: {words: 200}", {"limits": {"words": 1, "lines": 2}}, {"limits": {"words": 200}}),
        ("name: null", {"name": "x"}, {"name": None}),
    ],
)
def test_load_defaults(tmp_path, content, defaults, expected):
    path = tmp_path / "settings.yaml"
    path.write_text(content)
    assert load(path, defaults) == expected
    assert load(path, defaults=defaults) == expected


def test_load_defaults_missing_file(tmp_path):
    assert load(tmp_path / "absent.yaml", {"size": 3}) == {"size": 3}


@pytest.mark.parametrize("content", ["", " \n", "\t\n", "# comment\n", "\t\n# comment\n", "null", "{}"])
def test_load_defaults_empty_file(tmp_path, content):
    path = tmp_path / "settings.yaml"
    path.write_text(content)
    assert load(path, {"size": 3}) == {"size": 3}


@pytest.mark.parametrize("content", [None, "", "\t\n", "{}", "name: textkit"])
def test_load_leaves_defaults_unchanged(tmp_path, content):
    path = tmp_path / "settings.yaml"
    if content is not None:
        path.write_text(content)
    defaults = {"tags": ["a"]}
    settings = load(path, defaults)
    settings["tags"].append("b")
    settings["added"] = True
    assert defaults == {"tags": ["a"]}


@pytest.mark.parametrize("content", ["- a", "[]", "false", "0", "text"])
def test_load_defaults_not_a_mapping(tmp_path, content):
    path = tmp_path / "settings.yaml"
    path.write_text(content)
    with pytest.raises(ValueError, match=re.escape(str(path))):
        load(path, {"size": 3})


def test_load_defaults_refused_yaml(tmp_path):
    path = tmp_path / "settings.yaml"
    path.write_text("a: [")
    with pytest.raises(yaml.YAMLError):
        load(path, {"size": 3})


def test_load_defaults_directory(tmp_path):
    with pytest.raises(OSError):
        load(tmp_path, {"size": 3})


def test_load_none_as_defaults(tmp_path):
    path = tmp_path / "settings.yaml"
    assert load(path, None) == {}
    path.write_text("name: textkit")
    assert load(path, None) == {"name": "textkit"}
