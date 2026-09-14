"""Fixture que deve passar nas verificacoes do Ruff."""


def greeting(name: str) -> str:
    """Return a deterministic greeting for the fixture."""
    return f"Ola, {name}!"
