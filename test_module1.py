import pytest

def multiply(a, b):
    return a*b


def test_multiply(a, b):
    assert multiply(1, 0) == 0


class TestStringMethods():
    def test_upper(self):
        assert "hello".upper() == "HELLO"

    def  test_start(self):
        assert "hello".startswith("he")

    def test_numbers(self):
        assert (0.1, 0.2, 0.3) == pytest.approx([0.6])