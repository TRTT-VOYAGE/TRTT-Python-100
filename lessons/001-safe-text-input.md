# Lesson 001 — Normalize and validate text input

## Goal

Normalize ordinary text consistently before storing, comparing, or processing it. Validation should happen at the boundary where untrusted input enters a program.

## Implementation

Use `trtt_python_100.normalize_text(value)` to:
- Reject non-string input with `TypeError`
- Normalize canonically equivalent Unicode text to NFC
- Convert Windows and classic Mac line endings to newline characters
- Trim outer whitespace and collapse repeated horizontal whitespace
- Preserve intentional line breaks

Use `require_non_empty_text(value)` when blank values are not valid for the calling operation.

## Run the tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## Safety note

Normalization is not a substitute for context-specific validation, output encoding, authorization, or SQL parameterization. Do not treat normalized text as trusted HTML, shell input, SQL, or a filesystem path.
