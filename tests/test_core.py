import pytest

from etagmatch.core import ETag, ETagParseError
from etagmatch import any_match, format_etag, parse_etag, parse_etag_list, strong_match, weak_match


def test_parse_strong_etag():
    assert parse_etag('"abc"') == ETag("abc", weak=False)


def test_parse_weak_etag():
    assert parse_etag('W/"abc"') == ETag("abc", weak=True)


def test_parse_invalid_etag():
    with pytest.raises(ETagParseError):
        parse_etag("abc")


def test_parse_etag_list():
    parsed = parse_etag_list('W/"a", "b"')
    assert parsed == [ETag("a", weak=True), ETag("b", weak=False)]


def test_parse_wildcard():
    assert parse_etag_list("*") == "*"


def test_format_etag():
    assert format_etag(ETag("abc", weak=True)) == 'W/"abc"'
    assert format_etag("abc") == '"abc"'


def test_weak_match_ignores_weakness():
    assert weak_match('W/"abc"', '"abc"') is True


def test_strong_match_requires_strong_both_sides():
    assert strong_match('"abc"', '"abc"') is True
    assert strong_match('W/"abc"', '"abc"') is False


def test_any_match_weak_mode():
    candidates = parse_etag_list('W/"a", "b"')
    assert any_match(candidates, '"b"') is True


def test_any_match_strong_mode():
    candidates = parse_etag_list('W/"a", "b"')
    assert any_match(candidates, '"b"', strong=True) is True
    assert any_match(candidates, 'W/"b"', strong=True) is False


def test_any_match_wildcard():
    assert any_match("*", 'W/"anything"') is True


def test_format_rejects_embedded_quote():
    with pytest.raises(ValueError):
        format_etag('bad"etag')
