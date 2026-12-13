import pytest

def divide(a, b):
    return a / b

@pytest.mark.xfail(reason="Division by zero is not handled yet", strict=True)
def test_divide_by_zero():
    assert divide(1, 0) == 0

@pytest.mark.xfail(reason="Known bug", strict=True)
def test_sub_bug():
    result = 5-3
    assert result == 1