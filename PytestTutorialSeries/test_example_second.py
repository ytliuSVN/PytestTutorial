import pytest


def is_even_or_odd(num):
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

def test_even_number():
    result = is_even_or_odd(4)
    print(f"Testing (4): '{result}'")
    # assert result == "Even"

def test_odd_number():
    result = is_even_or_odd(5)
    print(f"Testing (5): '{result}'")
    # assert result == "Odd"

@pytest.mark.regression
def test_large_even_number():
    result = is_even_or_odd(100000000000000)
    print(f"Testing (1000000): '{result}'")
    assert result == "Even", f"Expected 'Even' but got '{result}'"