import pytest

def add_numbers(a, b):
    return a + b


@pytest.mark.parametrize("a, b, expected", [
    (2, 3, 5),
    (1, 1, 2),
    (0, 0, 0)
])

def test_add_numbers(a, b, expected):
    assert add_numbers(a, b) == expected