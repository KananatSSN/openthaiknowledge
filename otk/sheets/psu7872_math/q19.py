"""ข้อ 19 — A = (10/9)(8/7)(6/5)(4/3) = 128/63 and B = (9/8)(7/6)(5/4)(3/2) = 315/128, so A × B = 5.

The answer is A × B. ``check`` multiplies floats."""

from fractions import Fraction

PARAMS = {'A': ((1, 9), (3, 21), (5, 25), (7, 21)), 'B': ((2, 16), (4, 24), (6, 24), (8, 16))}
ANSWER = 5
VARIANTS = [{'A': ((1, 9), (3, 21))}, {'B': ((2, 16),)}, {'A': ((1, 1),), 'B': ((1, 3), (1, 2))}]


def solve(A=((1, 9), (3, 21), (5, 25), (7, 21)), B=((2, 16), (4, 24), (6, 24), (8, 16))):
    v = Fraction(1)
    for p, q in A + B:
        v *= 1 + Fraction(p, q)
    return int(v) if v.denominator == 1 else float(v)


def check(A=((1, 9), (3, 21), (5, 25), (7, 21)), B=((2, 16), (4, 24), (6, 24), (8, 16))):
    v = 1.0
    for p, q in A + B:
        v *= 1 + p / q
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
