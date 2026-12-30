"""ข้อ 2 — B = 3A/2, C = B/1.2 and D = 4C/5.

``check`` takes A = 1 and more numbers; k is the 1.2 in tenths."""
from fractions import Fraction

PARAMS = {'k': 12}
ANSWER = 1
VARIANTS = [{'k': 6}]


def solve(k=12):
    return Fraction(3, 2) / Fraction(k, 10) * Fraction(4, 5)


def check(k=12):
    out = set()
    for A in (1, 7, 40):
        B = Fraction(A) + Fraction(A, 2)
        C = B * 10 / k
        out.add((C - C / 5) / A)
    return out.pop() if len(out) == 1 else None

