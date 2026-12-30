"""ข้อ 3 — 1/2 + 1/4 + 1/6 + 1/12 = 1, so 1/8 and 1/10 go.

``check`` tests all pairs; d lists the denominators."""
from fractions import Fraction
from itertools import combinations

PARAMS = {'d': (2, 4, 6, 8, 10, 12)}
ANSWER = 18
VARIANTS = [{'d': (2, 4, 6, 9, 12, 13)}]


def solve(d=(2, 4, 6, 8, 10, 12)):
    rest = sum(Fraction(1, x) for x in d) - 1
    return next(x + y for x in d for y in d if x < y and Fraction(1, x) + Fraction(1, y) == rest)


def check(d=(2, 4, 6, 8, 10, 12)):
    out = [sum(p) for p in combinations(d, 2) if abs(sum(1 / x for x in d if x not in p) - 1) < 1e-12]
    return out[0] if len(out) == 1 else None

