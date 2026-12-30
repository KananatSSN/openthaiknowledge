"""ข้อ 42 — The full mark is 9 + 4 + 7 = 20 and 35% is 7: 21 + 3 + 126 + 105 + 35 + 42 + 1 = 333 ways.

``check`` lists the 4,096 answer patterns; pct is the percentage."""
from itertools import product
from math import comb

PARAMS = {'pct': 35}
ANSWER = 333
VARIANTS = [{'pct': 25}]


def solve(pct=35):
    goal = pct // 5
    return sum(comb(3, a) * comb(2, b) * comb(7, goal - 3 * a - 2 * b)
               for a in range(4) for b in range(3) if 0 <= goal - 3 * a - 2 * b <= 7)


def check(pct=35):
    marks = (3, 3, 3, 2, 2) + (1,) * 7
    return sum(100 * sum(m for m, r in zip(marks, row) if r) == pct * sum(marks) for row in product((0, 1), repeat=12))
