"""ข้อ 30 — 10 parts give 55 rectangles; that takes 9 lines.

``check`` draws line after line; r is the number of rectangles."""
from itertools import combinations

PARAMS = {'r': 55}
ANSWER = 8
VARIANTS = [{'r': 45}]


def solve(r=55):
    parts = next(p for p in range(1, 99) if p * (p + 1) // 2 == r)
    return parts - 2


def check(r=55):
    more = 0
    while len(list(combinations(range(3 + more), 2))) < r:      # two of the upright lines make a rectangle
        more += 1
    return more
