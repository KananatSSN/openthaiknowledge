"""ข้อ 24 — cost × 1.8 × 0.7 × 0.8 = 630 gives a cost of 625 baht.

The answer is the cost. ``check`` tries every whole cost."""

from fractions import Fraction

PARAMS = {'up': 80, 'cuts': (30, 20), 'paid': 630}
ANSWER = 625
VARIANTS = [{'paid': 504}, {'up': 50}, {'cuts': (25, 20), 'paid': 540}]


def solve(up=80, cuts=(30, 20), paid=630):
    k = Fraction(100 + up, 100)
    for c in cuts:
        k *= Fraction(100 - c, 100)
    v = paid / k
    return int(v) if v.denominator == 1 else float(v)


def check(up=80, cuts=(30, 20), paid=630):
    for cost in range(1, 100000):
        p = Fraction(cost) * (100 + up) / 100
        for c in cuts:
            p = p * (100 - c) / 100
        if p == paid:
            return cost
    return None
