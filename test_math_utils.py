from math_utils import add, is_even, average

def test_add():
    assert add(2, 3) == 5

def test_even():
    assert is_even(8)
    assert not is_even(7)

def test_average():
    assert average([2, 4, 6]) == 4
