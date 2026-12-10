"""ข้อ 15 — the rate fell from 36.12 to 35.91 baht: 0.21/36.12 = 0.58%.

The answer is the change in percent, rounded to 2 places. Rates are in satang. ``check`` uses floats."""

from fractions import Fraction

PARAMS = {'rate': 3612, 'euros': 10000, 'got': 359100}
ANSWER = 0.58
VARIANTS = [{'got': 360000}, {'rate': 3650}, {'euros': 5000, 'got': 179000}]
TOL = 1e-9


def solve(rate=3612, euros=10000, got=359100):
    new = Fraction(got * 100, euros)
    v = abs(rate - new) * 100 / rate
    return float(round(v, 2))


def check(rate=3612, euros=10000, got=359100):
    new = got / euros
    return round(abs(rate / 100 - new) / (rate / 100) * 100, 2)
