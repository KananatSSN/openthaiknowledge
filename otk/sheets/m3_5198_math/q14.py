"""ข้อ 14 — with rates A and C per day, A + C = 1/10 and 2A + C = 1/9 give A = 1/90 and C = 4/45, so the child alone takes 45/4 =
11.25 days. The printed key (option 3, 12 days) does not match, and no option is 11.25.

The answer is the child's days for d₁ (one adult and the child) and d₂ (two adults and the child). ``check`` simulates work done."""

from fractions import Fraction

PARAMS = {'d1': 10, 'd2': 9}
ANSWER = 11.25
VARIANTS = [{'d2': 8}, {'d1': 12, 'd2': 10}, {'d1': 6, 'd2': 4}]
TOL = 1e-9
NOTE = 'The printed key gives option 3 (12 days); the work rates give 45/4 = 11.25 days.'


def solve(d1=10, d2=9):
    A = Fraction(1, d2) - Fraction(1, d1)
    C = Fraction(1, d1) - A
    v = 1 / C
    return int(v) if v.denominator == 1 else float(v)


def check(d1=10, d2=9):
    import numpy as np
    A, C = np.linalg.solve(np.array([[1.0, 1.0], [2.0, 1.0]]), np.array([1 / d1, 1 / d2]))
    return float(1 / C)
