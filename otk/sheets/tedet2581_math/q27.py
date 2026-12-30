"""ข้อ 27 — 5 triangles with three lengths; 7-7-5, 7-7-7 and 7-12-7 are isosceles.

``check`` tests all choices; y is the longest yellow stick."""
from itertools import combinations

PARAMS = {'y': 15}
ANSWER = 8
VARIANTS = [{'y': 10}]


def solve(y=15):
    n = 0
    for r in (7, 14):
        for g in (7, 12):
            for w in (5, 7, y):
                n += abs(r - g) < w < r + g
    return n


def check(y=15):
    sticks = [('r', 7), ('r', 14), ('g', 7), ('g', 12), ('y', 5), ('y', 7), ('y', y)]
    A = B = 0
    for t in combinations(sticks, 3):
        if len({c for c, _ in t}) == 3:
            a, b, c = sorted(s for _, s in t)
            if a + b > c:
                if len({a, b, c}) == 3:
                    A += 1
                else:
                    B += 1
    return A + B

