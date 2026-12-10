import pytest
from app.simulation.physics.ohm import ohms_law


def test_basic():
    r = ohms_law(10, 5)
    assert r["current"] == 2.0
    assert r["power"] == 20.0


def test_zero_resistance():
    with pytest.raises(ValueError):
        ohms_law(10, 0)