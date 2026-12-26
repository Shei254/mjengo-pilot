import pytest

from textkit.posts import fits, post_length


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Hello", 5),
        ("", 0),
        ("cafe\u0301", 4),
        ("—", 1),
        ("…", 2),
        ("©", 1),
    ],
)
def test_plain_text(text, expected):
    assert post_length(text) == expected


@pytest.mark.parametrize("text, expected", [("日本語", 6), ("こんにちは", 10)])
def test_japanese(text, expected):
    assert post_length(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("😀", 2),
        ("👍🏽", 2),
        ("🇰🇪", 2),
        ("👨‍👩‍👧‍👦", 2),
        ("❤️", 2),
        ("1️⃣", 2),
        ("🧑‍💻", 2),
        ("🫱🏽‍🫲🏿", 2),
        ("🐦‍🔥", 2),
        ("Hello, world! 👋", 16),
    ],
)
def test_emoji(text, expected):
    assert post_length(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("https://example.com", 23),
        ("https://example.com/" + "a" * 100, 23),
        ("example.com", 23),
        ("EXAMPLE.COM", 23),
        ("a.com/b.com", 23),
        ("README.md", 23),
        ("https://en.wikipedia.org/wiki/A_(b)", 23),
        ("See https://example.com/a.", 28),
        ("see example.com!", 28),
        ("https://example.com?a=1.", 24),
        ("a.com b.com", 47),
        (" Ét.co", 24),
        ("日本語example.com", 29),
        ("日本語 https://example.com 👋", 33),
        ("example.com😀", 25),
        ("-https://example.com", 24),
        ("https://t.co/abc/def", 27),
        ("https://" + "a" * 63 + ".com", 23),
    ],
)
def test_link(text, expected):
    assert post_length(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("a@example.com", 13),
        ("#example.com", 12),
        ("$example.com", 12),
        ("-example.com", 12),
        ("_example.com", 12),
        ("example.notatld", 15),
        ("http://localhost", 16),
        ("例え.com", 8),
        ("https://t.co/" + "a" * 41, 54),
        ("https://" + "a" * 64 + ".com", 76),
        ("https://example.com/" + "a" * 4077, 4097),
        ("今日はとても天気がいいので公園まで散歩に行って写真をたくさん撮りましたexample.com", 81),
    ],
)
def test_not_a_link(text, expected):
    assert post_length(text) == expected


@pytest.mark.parametrize(
    "text, expected",
    [
        ("", True),
        ("x" * 280, True),
        ("日" * 140, True),
        ("x" * 281, False),
        ("日" * 141, False),
    ],
)
def test_fits(text, expected):
    assert fits(text) is expected
