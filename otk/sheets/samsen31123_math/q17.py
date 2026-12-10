"""ข้อ 17 — the six pairs average 1000 g, total 6000, and each ball is in 3 pairs: the balls weigh 2000 g.

The answer is the total weight. ``n`` balls weighed ``k`` at a time. ``check`` uses sample weights with that average."""

from fractions import Fraction

PARAMS = {'n': 4, 'k': 2, 'avg': 1000}
ANSWER = 2000
VARIANTS = [{'avg': 600}, {'n': 5}, {'n': 6, 'k': 3, 'avg': 900}]


def solve(n=4, k=2, avg=1000):
    from math import comb
    v = Fraction(comb(n, k) * avg, comb(n - 1, k - 1))
    return int(v) if v.denominator == 1 else float(v)


def check(n=4, k=2, avg=1000):
    from itertools import combinations
    from math import comb
    w = [1] * n
    sums = [sum(c) for c in combinations(w, k)]
    scale = Fraction(avg * comb(n, k), sum(sums))
    v = sum(w) * scale
    return int(v) if v.denominator == 1 else float(v)
