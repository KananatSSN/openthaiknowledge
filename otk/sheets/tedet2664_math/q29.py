"""ข้อ 29 — 36 with a marked top, and the 3 equilateral ones are counted three times.

``check`` tests all triples; n is the 9 points."""
from itertools import combinations

PARAMS = {'n': 9}
ANSWER = 30
VARIANTS = [{'n': 12}]


def solve(n=9):
    tops = n * ((n - 1) // 2)
    return tops - 2 * (n // 3) * (n % 3 == 0)


def check(n=9):
    return sum(len({min(u - v, n - u + v) for v, u in combinations(t, 2)}) < 3 for t in combinations(range(n), 3))

