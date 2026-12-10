"""ข้อ 15 — bills take 10% (32,400 left), travel 20% (25,920), food 30% (18,144) and insurance 10%: 16,329.60 baht left.

The answer is the money left. ``check`` subtracts step by step."""

from fractions import Fraction

PARAMS = {'pay': 36000, 'bills': (5, 2, 3), 'then': (20, 30, 10)}
ANSWER = 16329.6
VARIANTS = [{'pay': 40000}, {'then': (20, 30, 20)}, {'bills': (5, 2, 8)}]
TOL = 1e-6


def solve(pay=36000, bills=(5, 2, 3), then=(20, 30, 10)):
    v = Fraction(pay) * (100 - sum(bills)) / 100
    for p in then:
        v = v * (100 - p) / 100
    return float(v)


def check(pay=36000, bills=(5, 2, 3), then=(20, 30, 10)):
    v = pay - sum(pay * b / 100 for b in bills)
    for p in then:
        v -= v * p / 100
    return round(v, 6)
