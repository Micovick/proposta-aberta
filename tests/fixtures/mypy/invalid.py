"""Intentional type error for the mypy configuration smoke check."""


def invalid_return() -> str:
    """Return an incompatible type so mypy must report an error."""
    return 1
