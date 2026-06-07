# etagmatch-py

Small Python helpers for parsing, formatting, and comparing HTTP `ETag`, `If-None-Match`, and `If-Match` values.

## Why

ETag handling is tiny, but annoying to rewrite correctly in API gateways, middleware, and tests. `etagmatch-py` gives you a minimal, dependency-free utility layer for:

- parsing strong and weak ETags
- parsing `If-None-Match` / `If-Match` style lists
- formatting header-safe ETag values
- checking weak vs strong matches explicitly

## Installation

```bash
pip install etagmatch-py
```

## Quick start

```python
from etagmatch import parse_etag, parse_etag_list, weak_match, strong_match, any_match

etag = parse_etag('W/"v1"')
assert etag.value == "v1"
assert etag.weak is True

candidates = parse_etag_list('W/"v1", "v2"')
assert any_match(candidates, '"v2"') is True
assert strong_match('"v2"', '"v2"') is True
assert strong_match('W/"v2"', '"v2"') is False
```

## API

### `ETag`

Frozen dataclass with:

- `value: str`
- `weak: bool = False`

### `parse_etag(raw: str) -> ETag`

Parses a single ETag value like `"abc"` or `W/"abc"`.

### `parse_etag_list(raw: str) -> list[ETag] | str`

Parses `If-None-Match` / `If-Match` values.

Returns:

- `"*"` for wildcard
- `list[ETag]` for comma-separated ETag values

### `format_etag(etag: ETag | str, weak: bool | None = None) -> str`

Formats an `ETag` object or raw value into a valid ETag header string.

### `weak_match(left, right) -> bool`

Matches by ETag value, ignoring weak/strong distinction.

### `strong_match(left, right) -> bool`

Matches only when both ETags are strong and values are equal.

### `any_match(candidates, target, strong=False) -> bool`

Checks whether a parsed header candidate list matches a target ETag.

## MVP scope

This package intentionally focuses on the core ETag use case for Python services and tests.

Included:

- ETag parsing
- list parsing
- weak/strong comparison
- wildcard support
- formatting

Not included yet:

- full quoted-string escape handling beyond the common safe case
- direct framework integrations (FastAPI, Django, Starlette, Flask)
- request/response middleware helpers

## Development

```bash
python -m venv .venv
. .venv/bin/activate
pip install -e .[dev]
pytest
```

## CI note

A GitHub Actions workflow was prepared for this project during development, but the publishing token available in this run could not push `.github/workflows/*` files because it lacks `workflow` scope. The public repository was published without the CI file.

## License

MIT
