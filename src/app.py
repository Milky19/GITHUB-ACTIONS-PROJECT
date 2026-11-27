"""Small Python application for the CI/CD training lab."""


def health_check() -> dict:
    """Return the application health status."""
    return {"status": "ok", "service": "krishna-devops"}


def add_numbers(first: int, second: int) -> int:
    """Return the sum of two integers."""
    return first + second
