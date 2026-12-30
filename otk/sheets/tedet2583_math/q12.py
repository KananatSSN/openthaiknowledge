"""ข้อ 12 — 6√6/(2 + 2√6) = (18 − 3√6)/5.

``check`` computes with decimals and searches a and b; c is the 216."""
from fractions import Fraction
from math import floor, isqrt, sqrt

PARAMS = {'c': 216}
ANSWER = 3
VARIANTS = [{'c': 600}]


def solve(c=216):
    k = Fraction(isqrt(c // 6), 2)            # k root 6 over 1 + root 6
    return (6 * k - k) / 5


def check(c=216):
    v = sqrt(c) / (floor(sqrt(37)) + 2 * (sqrt(6) - floor(sqrt(6))))
    out = {(Fraction(a, 5), Fraction(b, 5)) for a in range(-60, 61) for b in range(-60, 61) if abs(a / 5 + b / 5 * sqrt(6) - v) < 1e-9}
    a, b = out.pop()
    return a + b if not out else None

