import pytest
from converter import celsius_to_fahrenheit, fahrenheit_to_celsius, celsius_to_kelvin, kelvin_to_celsius


def test_celsius_to_fahrenheit():
    assert celsius_to_fahrenheit(0) == 32
    assert celsius_to_fahrenheit(100) == 212


def test_fahrenheit_to_celsius():
    assert fahrenheit_to_celsius(32) == 0
    assert fahrenheit_to_celsius(212) == 100


def test_celsius_to_kelvin():
    assert celsius_to_kelvin(0) == 273.15
    assert celsius_to_kelvin(100) == 373.15


def test_kelvin_to_celsius():
    assert kelvin_to_celsius(273.15) == 0
    assert kelvin_to_celsius(373.15) == 100


def test_invalid_input():
    with pytest.raises(ValueError):
        celsius_to_fahrenheit("hot")
    with pytest.raises(ValueError):
        fahrenheit_to_celsius(None)


def test_below_absolute_zero():
    with pytest.raises(ValueError):
        celsius_to_kelvin(-300)


def test_negative_kelvin():
    with pytest.raises(ValueError):
        kelvin_to_celsius(-1)
