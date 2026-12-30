"""ข้อ 26 — 4x − 3y = 17, doubled 8x − 6y = 34.

``check`` searches a and b with three points of the line; c is the 34."""
from fractions import Fraction

PARAMS = {'c': 34}
ANSWER = 100
VARIANTS = [{'c': 51}]


def solve(c=34):
    return Fraction(c, 17) ** 2 * (16 + 9)


def check(c=34):
    pts = [(2 + 3 * t, -3 + 4 * t) for t in range(3)]
    out = [a * a + b * b for a in range(-40, 41) for b in range(-40, 41) if all(a * x + b * y == c for x, y in pts)]
    return out[0] if len(out) == 1 else None

