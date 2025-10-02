"""Triangle classification module.

Functions:
    classify_triangle(a, b, c): Return a string describing the triangle type.
    is_triangle(a, b, c): Return True if a, b, c can form a triangle.
"""

from math import isclose

def _validate_side(x):
    """Return a sanitized float if x is a positive (int/float) else raise ValueError."""
    if isinstance(x, bool):  # Avoid treating bool as int
        raise ValueError("Sides must be numeric, not bool.")
    try:
        xf = float(x)
    except (TypeError, ValueError) as exc:
        raise ValueError("Side must be numeric.") from exc
    if xf <= 0:
        raise ValueError("Sides must be > 0.")
    return xf


def is_triangle(a, b, c):
    """Check if sides a, b, c satisfy triangle inequality."""
    a, b, c = _validate_side(a), _validate_side(b), _validate_side(c)
    return (a + b > c) and (a + c > b) and (b + c > a)


def classify_triangle(a, b, c):
    """Classify a triangle by side lengths.

    Returns one of:
        - 'NotATriangle'
        - 'Equilateral'
        - 'Isosceles'
        - 'Scalene'
        With '-Right' suffix if it is a right triangle (e.g., 'Isosceles-Right').
    """
    try:
        a, b, c = _validate_side(a), _validate_side(b), _validate_side(c)
    except ValueError:
        return "NotATriangle"

    if not is_triangle(a, b, c):
        return "NotATriangle"

    # Determine side-based type
    if isclose(a, b) and isclose(b, c):
        base = "Equilateral"
    elif isclose(a, b) or isclose(a, c) or isclose(b, c):
        base = "Isosceles"
    else:
        base = "Scalene"

    # Right triangle check: compare squares with tolerance
    sides = sorted([a, b, c])
    right = isclose(sides[0] ** 2 + sides[1] ** 2, sides[2] ** 2, rel_tol=1e-9, abs_tol=1e-9)

    return f"{base}{'-Right' if right and base != 'Equilateral' else ''}"
