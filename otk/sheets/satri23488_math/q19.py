"""ข้อ 19 — the terms are multiplied by 2, 3, 4, 5 in turn, so the next is ×6: 30/3404 = 15/1702 and B − A = 1687.

The answer is B − A. ``check`` finds the multipliers from the printed terms."""

from fractions import Fraction

PARAMS = {'first': 81696, 'steps': 5}
ANSWER = 1687
VARIANTS = [{'first': 40848}, {'steps': 4}, {'first': 81696, 'steps': 3}]


def solve(first=81696, steps=5):
    x = Fraction(1, first)
    for k in range(2, steps + 2):
        x *= k
    return x.denominator - x.numerator


def check(first=81696, steps=5):
    terms = [Fraction(1, first)]
    k = 2
    while len(terms) < steps:
        terms.append(terms[-1] * k)
        k += 1
    ratios = [terms[i + 1] / terms[i] for i in range(len(terms) - 1)]
    nxt = terms[-1] * (ratios[-1] + 1)
    return nxt.denominator - nxt.numerator
