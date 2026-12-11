"""ข้อ 22 — 16 = 1 + (n + 1)/3 gives n = 44 middle terms; all 46 terms add to 46 · 17/2 = 391, so b₁ + … + b₄₄ = 391 − 17 = 374.

The answer is the sum of the terms strictly between the ends. ``check`` lists the terms."""

from fractions import Fraction

PARAMS = {'first': 1, 'last': 16, 'd': Fraction(1, 3)}
ANSWER = 374
VARIANTS = [{'d': Fraction(1, 2)}, {'first': 2, 'last': 20, 'd': 3}, {'first': -5, 'last': 5, 'd': Fraction(1, 4)}]


def solve(first=1, last=16, d=Fraction(1, 3)):
    total_terms = (last - first) / d + 1
    return total_terms * (first + last) / 2 - first - last


def check(first=1, last=16, d=Fraction(1, 3)):
    terms, t = [], first + d
    while t < last:
        terms.append(t)
        t += d
    assert t == last
    return sum(terms)
