"""ข้อ 2.9 — 27 ordered draws; a right triangle needs exactly 3, 4, 5 in some order: 6/27 = 2/9.

The answer is the probability. ``check`` lists every draw and tests Pythagoras."""

from fractions import Fraction

PARAMS = {'pens': (3, 4, 5)}
ANSWER = 2 / 9
VARIANTS = [{'pens': (5, 12, 13)}, {'pens': (3, 4, 6)}, {'pens': (6, 8, 10, 7)}]
TOL = 1e-12


def solve(pens=(3, 4, 5)):
    from itertools import permutations
    n = len(pens)
    ok = set()
    for a, b, c in permutations(pens, 3):
        if a * a + b * b == c * c:
            ok.add(tuple(sorted((a, b, c))))
    return float(Fraction(6 * len(ok), n ** 3))


def check(pens=(3, 4, 5)):
    from itertools import product
    n = len(pens)
    good = sum(1 for t in product(pens, repeat=3) if sorted(t)[0] ** 2 + sorted(t)[1] ** 2 == sorted(t)[2] ** 2)
    return good / n ** 3
