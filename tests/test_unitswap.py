import pytest

from unitswap import convert, supported_units


def test_length():
    assert convert(1, "km", "m") == 1000
    assert convert(1, "mi", "km") == 1.609344


def test_mass():
    assert convert(1, "kg", "lb") == 2.204623


def test_time():
    assert convert(1, "h", "min") == 60


def test_data():
    assert convert(1, "GiB", "MB") == 1073.741824


def test_temperature():
    assert convert(100, "C", "F") == 212
    assert convert(32, "F", "C") == 0
    assert convert(0, "C", "K") == 273.15


def test_errors():
    with pytest.raises(ValueError):
        convert(1, "kg", "m")
    with pytest.raises(ValueError):
        convert(1, "parsec", "m")


def test_supported():
    assert "km" in supported_units()["length"]
