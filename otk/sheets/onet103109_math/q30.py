"""ข้อ 30 — Of the 10 pairs only 90°, 95° and 115° are not acute: 7/10.

``check`` measures the angles from the directions; gaps are the angles in order."""
from itertools import combinations
from math import cos, radians

PARAMS = {'gaps': (20, 30, 40, 25)}
ANSWER = 0.7
TOL = 1e-09
VARIANTS = [{'gaps': (20, 30, 25, 40)}]


def solve(gaps=(20, 30, 40, 25)):
    sums = [sum(gaps[i:j]) for i in range(4) for j in range(i + 1, 5)]
    return sum(v < 90 for v in sums) / len(sums)


def check(gaps=(20, 30, 40, 25)):
    rays = [0]
    for g in gaps:
        rays.append(rays[-1] + g)
    pairs = list(combinations(rays, 2))
    return sum(cos(radians(b - a)) > 1e-12 for a, b in pairs) / len(pairs)
