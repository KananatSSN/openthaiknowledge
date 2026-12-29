"""ข้อ 35 — 500 with a blank: 16 ways; 300 with 200: 1 way; of 190 pairs.

``check`` lists the pairs."""
from itertools import combinations

PARAMS = {'total': 500}
ANSWER = 17 / 190
VARIANTS = [{'total': 1000}]


def solve(total=500):
    return (16 * (total in (1000, 500, 300, 200)) + (total in (1500, 1300, 1200, 800, 700, 500))) / 190


def check(total=500):
    c = list(combinations([1000, 500, 300, 200] + [0] * 16, 2))
    return sum(a + b == total for a, b in c) / len(c)
