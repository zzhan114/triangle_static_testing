"""Pytest tests for triangle classification.

Run locally:
    pip install -r requirements.txt
    pytest -q --maxfail=1
    coverage run -m pytest -q && coverage html && coverage report
"""
import math
import pytest
from triangle import classify_triangle, is_triangle

def test_not_a_triangle_negative_and_zero():
    assert classify_triangle(0, 1, 1) == "NotATriangle"
    assert classify_triangle(-1, 2, 2) == "NotATriangle"
    assert classify_triangle(1, 2, 3) == "NotATriangle"  # boundary: degenerate

def test_not_a_triangle_types():
    assert classify_triangle("a", 2, 3) == "NotATriangle"
    assert classify_triangle(True, 2, 2) == "NotATriangle"

def test_equilateral():
    assert classify_triangle(3, 3, 3) == "Equilateral"
    assert classify_triangle(5.0, 5.0, 5.0) == "Equilateral"

def test_isosceles():
    assert classify_triangle(3, 3, 2) == "Isosceles"
    assert classify_triangle(3, 2, 3) == "Isosceles"
    assert classify_triangle(2, 3, 3) == "Isosceles"

def test_scalene():
    assert classify_triangle(4, 5, 6) == "Scalene"

def test_right_scalene():
    assert classify_triangle(3, 4, 5) == "Scalene-Right"
    assert classify_triangle(5, 3, 4) == "Scalene-Right"

def test_isosceles_right():
    # isosceles right triangle: legs a, a, a*sqrt(2)
    a = 5
    c = a * math.sqrt(2)
    assert classify_triangle(a, a, c) == "Isosceles-Right"

def test_is_triangle_true_false():
    assert is_triangle(3, 4, 5) is True
    assert is_triangle(2, 2, 3) is True
    assert is_triangle(1, 2, 3) is False

def test_float_inputs_and_tolerance():
    assert classify_triangle(0.3, 0.4, 0.5) == "Scalene-Right"
    # tiny tolerance differences shouldn't change classification
    assert classify_triangle(1.0000000001, 1.0, 1.0) == "Isosceles"

def test_large_values():
    # no overflow; uses isclose for right check
    assert classify_triangle(30000, 40000, 50000) == "Scalene-Right"

def test_equilateral_not_right():
    assert classify_triangle(7, 7, 7) == "Equilateral"
