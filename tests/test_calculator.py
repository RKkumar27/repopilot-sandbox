import pytest
from calculator import add, apply_discount, divide

def test_add():
    assert add(2, 3) == 5

def test_divide():
    assert divide(10, 2) == 5.0
    with pytest.raises(ValueError):
        divide(10, 0)

def test_apply_discount():
    assert apply_discount(100, 20) == 80.0
    with pytest.raises(ValueError):
        apply_discount(100, 150)
    with pytest.raises(ValueError):
        apply_discount(-50, 10)