"""ข้อ 9 — 1.25c − 70 = 0.9c gives c = 200 baht.

The answer is the cost. ``check`` tries costs."""

from fractions import Fraction

PARAMS = {'up': 25, 'off': 70, 'loss': 10}
ANSWER = 200
VARIANTS = [{'off': 105}, {'up': 40, 'off': 100}, {'loss': 15}]


def solve(up=25, off=70, loss=10):
    v = Fraction(off * 100, up + loss)
    return int(v) if v.denominator == 1 else float(v)


def check(up=25, off=70, loss=10):
    return next((c for c in range(1, 10 ** 5) if c * (100 + up) - off * 100 == c * (100 - loss)), None)
