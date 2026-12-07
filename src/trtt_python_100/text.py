"""Small, dependency-free text validation helpers."""

from __future__ import annotations

import unicodedata


def normalize_text(value: str) -> str:
    """Normalize user-provided text while preserving intentional line breaks.

    Raises:
        TypeError: If value is not a string.
    """
    if not isinstance(value, str):
        raise TypeError("value must be a string")

    normalized = unicodedata.normalize("NFC", value)
    normalized = normalized.replace("\r\n", "\n").replace("\r", "\n")
    lines = [" ".join(line.split()) for line in normalized.split("\n")]
    return "\n".join(lines).strip()


def require_non_empty_text(value: str) -> str:
    """Return normalized text or raise ValueError when it is blank."""
    normalized = normalize_text(value)
    if not normalized:
        raise ValueError("value must contain non-whitespace text")
    return normalized
