"""ข้อ 30 — For x < y: y = 1 and x = 0 or −1; for x ≥ y there is no solution. 1 + 2.

``check`` looks for the places where the equations change their sign; c is the 2."""
from fractions import Fraction
from math import isqrt

PARAMS = {'c': 2}
ANSWER = 3
VARIANTS = [{'c': 4}]


def solve(c=2):
    total = Fraction(0)
    # x < y: the second equation gives y = c / 2, the first x^2 + xy + y^2 - y = 0
    y = Fraction(c, 2)
    if y * y - 4 * (y * y - y) >= 0:
        d = y * y - 4 * (y * y - y)
        r = Fraction(isqrt(int(d)))
        total += sum(x * x + y * y for x in {(-y + r) / 2, (-y - r) / 2} if x < y)
    # x >= y: y = c - x, so x^2 - (c + 1) x + c^2 = 0
    assert (c + 1) ** 2 - 4 * c * c < 0
    return total


def check(c=2):
    out = 0
    for i in range(-400, 401):
        for j in range(-400, 401):
            x, y = i / 40, j / 40
            if max(x, y) == x * x + x * y + y * y and min(x, y) == x + 2 * y - c:
                out += x * x + y * y
    return out
