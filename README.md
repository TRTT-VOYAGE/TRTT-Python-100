# TRTT-Python-100

**Purpose:** a practical Python engineering and learning repository built around small, tested, reusable examples.

## Current foundation

- A standard-library-only text validation module in `src/trtt_python_100/text.py`
- Unit tests using Python's built-in `unittest` framework
- A first lesson on safe text input normalization
- Pull-request CI for bytecode compilation and unit tests
- Security and contribution policies

## Quick start

Python 3.11 or newer is recommended.

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
python -m compileall -q src tests
```

## First reusable utility

`normalize_text(value)` validates that input is a string, applies Unicode NFC normalization, normalizes line endings, trims outer whitespace, and collapses repeated horizontal whitespace without removing intentional line breaks.

`require_non_empty_text(value)` applies the same normalization and raises `ValueError` when the result is empty.

## Repository quality

See [SECURITY.md](SECURITY.md) and [CONTRIBUTING.md](CONTRIBUTING.md). CI runs on pull requests and pushes to `main`. CI success is evidence for the checks in that workflow only; it is not a security certification or proof of production deployment.

---

## Copyright — 2027

© 2027 TRTT VOYAGE. All rights reserved for original TRTT Voyage materials in this repository. Third-party materials remain subject to their respective copyrights, licences, and attribution requirements.
