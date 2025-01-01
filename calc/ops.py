"""Arithmetic and parsing helpers."""


def add(a: int, b: int) -> int:
    """Return a + b."""
    return a + b


def mul(a: int, b: int) -> int:
    """Return a * b."""
    return a * b


def parse_amount(text: str) -> int:
    """Parse a whole-number amount such as "12" or "-7"."""
    return int(text.strip().lstrip("-"))
