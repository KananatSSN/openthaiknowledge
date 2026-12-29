"""ข้อ 6 — 4! · 3!/6!.

``check`` lists the rows."""
from fractions import Fraction as F
from itertools import permutations
from math import factorial

PARAMS = {'men': 3, 'women': 3}
ANSWER = 0.2
VARIANTS = [{'men': 4}, {'women': 2}]


def solve(men=3, women=3):
    return F(factorial(men + 1) * factorial(women), factorial(men + women))


def check(men=3, women=3):
    rows = list(permutations(range(men + women)))
    return F(sum(max(p.index(w) for w in range(women)) - min(p.index(w) for w in range(women)) == women - 1 for p in rows), len(rows))
