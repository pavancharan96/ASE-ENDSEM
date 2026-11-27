import pytest

from calculator import add, subtract


def test_add_positive_numbers():
    assert add(2, 3) == 5


def test_add_negative_number():
    assert add(-2, 3) == 1


def test_subtract_numbers():
    assert subtract(7, 4) == 3
