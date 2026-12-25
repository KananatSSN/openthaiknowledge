"""ข้อ 18 — P = k(x − 1)(x − 2)(x − 3) with 6k = 5, and P′(1) = k(−1)(−2) = 5/3.

5 is ``v``. ``check`` takes difference quotients that are exact for a cubic."""
from fractions import Fraction

PARAMS = {'v': 5}
ANSWER = Fraction(5, 3)
VARIANTS = [{'v': 6}, {'v': -3}, {'v': 12}]


def solve(v):
    return Fraction(v, 3)


def check(v):
    raw = lambda x: (x - 1) * (x - 2) * (x - 3)
    P = lambda x: Fraction(v, raw(4)) * raw(Fraction(x))
    D = lambda h: (P(1 + h) - P(1 - h)) / (2 * h)
    return (4 * D(Fraction(1, 2)) - D(Fraction(1))) / 3
