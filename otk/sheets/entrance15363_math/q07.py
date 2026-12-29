"""ข้อ 7 — an odd sum needs 1 or 3 odd numbers, and an even one is then drawn too: 160/330, 0.48 to two places.

``check`` lists every draw."""
from itertools import combinations
from math import comb, prod

PARAMS = {'n': 11, 'k': 4}
ANSWER = 0.48
VARIANTS = [{'n': 9}, {'n': 8, 'k': 3}]


def solve(n=11, k=4):
    odd, even = (n + 1) // 2, n // 2
    return round(sum(comb(odd, j) * comb(even, k - j) for j in range(1, k, 2)) / comb(n, k), 2)


def check(n=11, k=4):
    draws = list(combinations(range(1, n + 1), k))
    return round(sum(prod(d) % 2 == 0 and sum(d) % 2 == 1 for d in draws) / len(draws), 2)
