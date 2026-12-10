"""ข้อ 16 — 2% of 15000 is 300 interest, so she withdraws 15300 baht (option 2).

The answer is the amount withdrawn after one year. The item asks for the way to compute it; the answer records the value of the keyed expression. ``check`` multiplies by 1.02."""

from fractions import Fraction

PARAMS = {'P': 15000, 'r': 2}
ANSWER = 15300
VARIANTS = [{'r': 3}, {'P': 20000}, {'P': 8000, 'r': 5}]
TOL = 1e-9


def solve(P=15000, r=2):
    v = Fraction(P * r, 100) + P
    return int(v) if v.denominator == 1 else float(v)


def check(P=15000, r=2):
    return P * (1 + r / 100)
