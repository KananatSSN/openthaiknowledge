"""ข้อ 18 — Six of the twelve cats are เก้าแต้ม, so P(at least one in 3) = 1 − C(6, 3)/C(12, 3) = 10/11.

``check`` lists every draw."""
import math
from fractions import Fraction
from itertools import combinations

PARAMS = {'total': 12, 'ratio': (3, 2, 1), 'draw': 3}
ANSWER = Fraction(10, 11)
VARIANTS = [{'draw': 2}, {'total': 18}, {'ratio': (1, 2, 1)}]


def solve(total=12, ratio=(3, 2, 1), draw=3):
    first = total * ratio[0] // sum(ratio)
    return 1 - Fraction(math.comb(total - first, draw), math.comb(total, draw))


def check(total=12, ratio=(3, 2, 1), draw=3):
    cats = [kind for kind, r in enumerate(ratio) for _ in range(total * r // sum(ratio))]
    draws = list(combinations(cats, draw))
    return Fraction(sum(1 for d in draws if 0 in d), len(draws))
