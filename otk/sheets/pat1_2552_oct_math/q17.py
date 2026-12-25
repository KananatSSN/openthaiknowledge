"""ข้อ 17 — (C(9, 4) + 3·C(9, 3))/C(12, 4) = 378/495 = 42/55, as the key says. It is not among the choices; 14/55 is for no broken bulb.

``good``, ``bad``, ``draw`` and ``most`` are the 9, 3, 4 and 1. ``check`` lists the draws."""
from fractions import Fraction
from itertools import combinations
from math import comb

PARAMS = {'good': 9, 'bad': 3, 'draw': 4, 'most': 1}
ANSWER = Fraction(42, 55)
VARIANTS = [{'most': 0}, {'bad': 2, 'good': 8}, {'draw': 3, 'most': 2}]


def solve(good, bad, draw, most):
    return Fraction(sum(comb(bad, k) * comb(good, draw - k) for k in range(most + 1)), comb(good + bad, draw))


def check(good, bad, draw, most):
    draws = list(combinations([0] * good + [1] * bad, draw))
    return Fraction(sum(sum(d) <= most for d in draws), len(draws))
