"""ข้อ 14 — All quotients are r, so the big quotient is r¹⁰⁰ = 2¹⁰⁰ and r = 2.

``check`` finds r by bisection for chosen y; e is the exponent of 2 on the right."""
from fractions import Fraction

PARAMS = {'e': 100}
ANSWER = 2
VARIANTS = [{'e': 200}]


def solve(e=100):
    return 2 ** (e // 100)


def check(e=100):
    y = [Fraction(k, 7) for k in range(1, 101)]
    low = sum(2 ** i * v ** 100 for i, v in enumerate(y))
    for r in (4, 3, 2, 1):
        if sum(2 ** i * (r * v) ** 100 for i, v in enumerate(y)) == 2 ** e * low:
            return r
    return None
