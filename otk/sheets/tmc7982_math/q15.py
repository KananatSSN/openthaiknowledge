"""ข้อ 15 — tan((A + B)/2) = √5/√3, so sin C = sin(A + B) = √(15/16) and r + s = 31.

No real triangle has these sums (the numbers force B ≈ −16°), so the answer follows formally. ``check`` finds the two
angles from the sums; p is the 3 in 1/√3."""
from fractions import Fraction
from math import acos, atan2, gcd, hypot, sin, sqrt

PARAMS = {'p': 3}
ANSWER = 31
VARIANTS = [{'p': 7}]


def solve(p=3):
    v = Fraction(4 * 5 * p, (p + 5) ** 2)
    return v.numerator + v.denominator


def check(p=3):
    s, c = 1 / sqrt(p), 1 / sqrt(5)
    middle, half = atan2(s, c), acos(hypot(s, c) / 2)
    A, B = middle + half, middle - half
    assert abs(sin(A) + sin(B) - s) < 1e-12
    v = sin(A + B) ** 2
    d = next(d for d in range(1, 400) if abs(v * d - round(v * d)) < 1e-9)
    n = round(v * d)
    assert gcd(n, d) == 1
    return n + d
