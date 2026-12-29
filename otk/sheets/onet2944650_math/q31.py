"""ข้อ 31 — Of the 10 pairs, 3, 2, 3, 6 and 5 fit the options.

``solve`` counts each case; ``check`` lists the pairs."""
from itertools import combinations
from math import comb

PARAMS = {'gap': 3}                             # difference in option 2
ANSWER = 2
VARIANTS = [{'gap': 1}]                         # 4 pairs; options 1 and 3 tie at 3


def solve(gap=3):
    n = [comb(3, 2), 5 - gap, comb(3, 2), 10 - 4, 1 + 2 + 2]
    good = [i for i, v in enumerate(n, 1) if v == min(n)]
    return good[0] if len(good) == 1 else good


def check(gap=3):
    pairs = list(combinations(range(1, 6), 2))
    tests = (lambda a, b: a % 2 and b % 2, lambda a, b: b - a == gap, lambda a, b: b < 4, lambda a, b: a + b > 5, lambda a, b: a + b in (2, 3, 5, 7))
    n = [sum(bool(t(a, b)) for a, b in pairs) for t in tests]
    good = [i for i in range(1, 6) if n[i - 1] == min(n)]
    return good[0] if len(good) == 1 else good
