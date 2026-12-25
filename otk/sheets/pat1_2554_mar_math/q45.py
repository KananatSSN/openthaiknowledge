"""ข้อ 45 — taking 2 off the second and 4 off the third number leaves any three of 10: C(10, 3) = 120.

``n`` and ``gap`` are the 14 and 3. ``check`` lists the subsets."""
from itertools import combinations
from math import comb

PARAMS = {'n': 14, 'gap': 3}
ANSWER = 120
VARIANTS = [{'n': 10}, {'gap': 1}, {'n': 20, 'gap': 5}]


def solve(n, gap):
    return comb(n - 2 * (gap - 1), 3)


def check(n, gap):
    return sum(b - a >= gap and c - b >= gap for a, b, c in combinations(range(1, n + 1), 3))
