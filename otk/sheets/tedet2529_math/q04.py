"""ข้อ 4 — The way is a quadrilateral.

``check`` measures the angles with coordinates; s is the number of its corners."""
from cmath import phase
from math import degrees

PARAMS = {'s': 4}
ANSWER = 360
TOL = 1e-06
VARIANTS = [{'s': 3}]


def solve(s=4):
    return 180 * (s - 2)


def check(s=4):
    way = [complex(-26, 0), complex(-139, 0), complex(-91, 106), complex(-22, 74)][:s]
    total = 0
    for k in range(s):
        a, b, c = way[k - 1], way[k], way[(k + 1) % s]
        total += abs(degrees(phase((a - b) / (c - b))))
    return round(total, 6)

