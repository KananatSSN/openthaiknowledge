"""ข้อ 33 — choose 4 couples and one from each: 15 · 16/495 = 0.4848…, printed as 0.48.

The answer is rounded to two places. ``check`` lists the choices."""
from itertools import combinations
from math import comb

PARAMS = {'couples': 6, 'k': 4}
ANSWER = 0.48
VARIANTS = [{'couples': 5}, {'k': 3}]


def solve(couples=6, k=4):
    return round(comb(couples, k) * 2 ** k / comb(2 * couples, k), 2)


def check(couples=6, k=4):
    rows = list(combinations(range(2 * couples), k))
    return round(sum(len({p // 2 for p in r}) == k for r in rows) / len(rows), 2)
