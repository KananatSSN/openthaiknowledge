"""ข้อ 8 — 5 · 840 · 3/4 = 3150, so 7 bags.

``check`` buys bag by bag; h is the height."""
from math import ceil

PARAMS = {'h': 12}
ANSWER = 7
VARIANTS = [{'h': 16}]


def solve(h=12):
    return ceil(5 * 70 * h * 3 / 4 / 500)


def check(h=12):
    need, bags = 5 * 7 * 10 * h * 3 // 4, 0
    while bags * 500 < need:
        bags += 1
    return bags

