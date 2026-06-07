from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable, Optional


@dataclass(frozen=True, slots=True)
class ETag:
    value: str
    weak: bool = False

    def __str__(self) -> str:
        return format_etag(self)


class ETagParseError(ValueError):
    """Raised when an ETag or ETag list cannot be parsed."""


def parse_etag(raw: str) -> ETag:
    """Parse a single ETag value like '"abc"' or 'W/"abc"'."""
    if raw is None:
        raise ETagParseError("ETag value cannot be None")

    text = raw.strip()
    weak = False

    if text.startswith("W/"):
        weak = True
        text = text[2:].strip()

    if len(text) < 2 or not (text.startswith('"') and text.endswith('"')):
        raise ETagParseError(f"Invalid ETag: {raw!r}")

    inner = text[1:-1]
    if '"' in inner:
        raise ETagParseError(f"Invalid ETag: {raw!r}")

    return ETag(value=inner, weak=weak)


def parse_etag_list(raw: str) -> list[ETag] | str:
    """Parse an If-None-Match/If-Match style header.

    Returns '*' for wildcard, otherwise a list of ETag objects.
    """
    if raw is None:
        raise ETagParseError("ETag list cannot be None")

    text = raw.strip()
    if text == "*":
        return "*"
    if not text:
        return []

    parts = [part.strip() for part in text.split(",")]
    if any(not part for part in parts):
        raise ETagParseError(f"Invalid ETag list: {raw!r}")

    return [parse_etag(part) for part in parts]


def format_etag(etag: ETag | str, weak: Optional[bool] = None) -> str:
    """Format an ETag object or raw value into a header-safe ETag string."""
    if isinstance(etag, ETag):
        value = etag.value
        weak_flag = etag.weak if weak is None else weak
    else:
        value = etag
        weak_flag = bool(weak)

    if '"' in value:
        raise ValueError("ETag value cannot contain double quotes")

    prefix = "W/" if weak_flag else ""
    return f'{prefix}"{value}"'


def weak_match(left: ETag | str, right: ETag | str) -> bool:
    """Return True if two ETags weakly match."""
    a = parse_etag(left) if isinstance(left, str) else left
    b = parse_etag(right) if isinstance(right, str) else right
    return a.value == b.value


def strong_match(left: ETag | str, right: ETag | str) -> bool:
    """Return True if two ETags strongly match."""
    a = parse_etag(left) if isinstance(left, str) else left
    b = parse_etag(right) if isinstance(right, str) else right
    return not a.weak and not b.weak and a.value == b.value


def any_match(candidates: Iterable[ETag] | str, target: ETag | str, *, strong: bool = False) -> bool:
    """Check whether a target ETag matches a parsed header candidate list.

    Pass the output of parse_etag_list() as candidates. Wildcard '*' matches everything.
    """
    probe = parse_etag(target) if isinstance(target, str) else target

    if candidates == "*":
        return True

    matcher = strong_match if strong else weak_match
    return any(matcher(candidate, probe) for candidate in candidates)
