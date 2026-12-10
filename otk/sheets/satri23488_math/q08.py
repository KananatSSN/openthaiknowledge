"""ข้อ 8 — 3 h 30 min counts as 4 hours: 40 + 3 × 16 = 88 baht.

The answer is the fee. ``check`` charges hour by hour."""

from fractions import Fraction

PARAMS = {'mins': 210, 'first': 40, 'f': (2, 5)}
ANSWER = 88
VARIANTS = [{'mins': 300}, {'first': 50}, {'f': (1, 2)}]


def solve(mins=210, first=40, f=(2, 5)):
    import math
    hours = math.ceil(mins / 60)
    v = first + (hours - 1) * first * Fraction(*f)
    return int(v) if v.denominator == 1 else float(v)


def check(mins=210, first=40, f=(2, 5)):
    fee, h, t = 0, 0, 0
    while t < mins:
        h += 1
        fee += first if h == 1 else first * f[0] / f[1]
        t += 60
    return int(round(fee)) if abs(fee - round(fee)) < 1e-9 else fee
