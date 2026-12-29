"""ข้อ 38 — Equality needs x/3 − 3x/5 = 9/2 − 5/2 = 2, x = −15/2, so x ≠ −15/2.

x/p − c ≠ qx/r − d; the answer is the excluded value. ``check`` clears denominators."""
from fractions import Fraction

PARAMS = {'p': 3, 'c': Fraction(9, 2), 'q': 3, 'r': 5, 'd': Fraction(5, 2)}
ANSWER = Fraction(-15, 2)
VARIANTS = [{'c': Fraction(1, 2)}, {'p': 4}, {'q': 1, 'r': 7}]


def solve(p=3, c=Fraction(9, 2), q=3, r=5, d=Fraction(5, 2)):
    return (c - d) / (Fraction(1, p) - Fraction(q, r))


def check(p=3, c=Fraction(9, 2), q=3, r=5, d=Fraction(5, 2)):
    def gap(x):                                  # both sides times pr
        return r * x - p * r * c - p * q * x + p * r * d

    return -gap(0) / (gap(1) - gap(0))
