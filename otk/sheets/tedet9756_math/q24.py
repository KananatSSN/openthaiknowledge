"""ข้อ 24 — A = (0, 6), B = (8, 0): the height is 48/10.

``check`` walks along AB to the nearest point; c is the shift 6."""
from fractions import Fraction
from math import hypot

PARAMS = {'c': 6}
ANSWER = 24
VARIANTS = [{'c': 9}]


def solve(c=6):
    return 5 * Fraction(c * 4, 5)


def check(c=6):
    low, high = 0.0, 4 * c / 3
    far = lambda x: hypot(x, -3 * x / 4 + c)
    for _ in range(200):
        p, q = low + (high - low) / 3, high - (high - low) / 3
        low, high = (low, q) if far(p) < far(q) else (p, high)
    return round(5 * far(low), 6)

