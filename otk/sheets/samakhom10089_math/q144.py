"""ข้อ 144 — Sides 1, 2 and 3: 10 · 9 + 9 · 8 + 8 · 7 = 218.

``check`` counts pairs of lines of each kind; area is the largest area allowed."""
from itertools import combinations

PARAMS = {'area': 9}
ANSWER = 218
VARIANTS = [{'area': 16}]


def solve(area=9):
    return sum((11 - s) * (10 - s) for s in range(1, 10) if s * s <= area)


def check(area=9):
    rows, cols = list(combinations(range(11), 2)), list(combinations(range(10), 2))
    return sum(b - a == d - c and (b - a) * (d - c) <= area for a, b in rows for c, d in cols)
