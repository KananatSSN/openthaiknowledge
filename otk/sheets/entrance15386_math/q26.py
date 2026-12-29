"""ข้อ 26 — n(n − 1)/2 = 36.

``check`` counts pairs for growing n."""
from itertools import combinations

PARAMS = {'games': 36}
ANSWER = 9
VARIANTS = [{'games': 28}, {'games': 66}]


def solve(games=36):
    return round((1 + (1 + 8 * games) ** 0.5) / 2)


def check(games=36):
    return next(n for n in range(2, 60) if len(list(combinations(range(n), 2))) == games)
