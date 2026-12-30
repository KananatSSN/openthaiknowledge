"""ข้อ 12 — u ⟂ u × v: 7 + 5x + 8 = 0 gives x = −3.

``check`` looks for a vector v that really gives the product; c is the last part of u × v."""
from fractions import Fraction

PARAMS = {'c': 2}
ANSWER = -3
VARIANTS = [{'c': 7}]


def solve(c=2):
    return Fraction(-(7 + 4 * c), 5)


def check(c=2):
    # with v = (0, b, d): x·d − 4b = 7, −d = 5 and b = c; the first part decides x
    d, b = -5, c
    x = Fraction(7 + 4 * b, d)
    u, v = (1, x, 4), (0, b, d)
    assert (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]) == (7, 5, c)
    return x
