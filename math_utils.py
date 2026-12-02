"""Simple, clean utility functions."""

def add(a: int, b: int) -> int:
    return a + b

def is_even(value: int) -> bool:
    return value % 2 == 0

def average(values: list[float]) -> float:
    if not values:
        return 0.0
    return sum(values) / len(values)
