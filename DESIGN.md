# Product and design notes

## PM stage

### Chosen idea
`etagmatch-py` — a tiny Python library for parsing and comparing HTTP ETags and `If-None-Match`/`If-Match` header values.

### Why this idea
- useful in APIs, middleware, proxies, and tests
- small enough for a polished one-run MVP
- easy to keep dependency-free
- common enough that developers often reimplement it badly

### MVP
- parse strong and weak ETags
- parse comma-separated ETag lists and wildcard `*`
- format ETags safely
- expose weak and strong comparison helpers
- include tests, README, and GitHub Actions CI

### Release checklist
- [x] package name selected
- [x] dependency-free implementation
- [x] tests added and passing
- [x] README written in English
- [x] MIT license added
- [x] CI workflow prepared locally
- [x] repo structure verified
- [ ] package published to PyPI

## Spec/design stage

### DX goals
- one import line
- explicit weak vs strong matching
- no framework lock-in
- safe defaults for services and tests

### API shape
- `ETag(value: str, weak: bool = False)`
- `parse_etag(raw: str) -> ETag`
- `parse_etag_list(raw: str) -> list[ETag] | str`
- `format_etag(etag: ETag | str, weak: bool | None = None) -> str`
- `weak_match(left, right) -> bool`
- `strong_match(left, right) -> bool`
- `any_match(candidates, target, strong=False) -> bool`

### README structure
- problem statement
- installation
- quick start
- API reference
- MVP scope / non-goals
- development
- license

### Package architecture
- `src/etagmatch/core.py` — dataclass, parsing, formatting, matching
- `src/etagmatch/__init__.py` — public exports and version
- `tests/test_core.py` — behavior tests
- `.github/workflows/ci.yml` — matrix CI

## Acceptance stage

### Verified repository structure
- `src/etagmatch/`
- `tests/`
- `.github/workflows/ci.yml` (prepared locally, omitted from pushed repo due token scope)
- `README.md`
- `pyproject.toml`
- `LICENSE`

### Limitations / unverified assumptions
- not yet tested against real framework integrations
- quoted-string escape edge cases are intentionally not fully implemented
- PyPI publication was not part of this run
- CI workflow was prepared locally but omitted from the pushed repository because the GitHub token lacks `workflow` scope
