"""ข้อ 18 — The sheet is a square with the side √18; the way is √(18 + 18/4) = √22.5 = (3/2)√10.

``check`` searches the shortest way through a point at half height; area is the 18."""
from math import hypot, sqrt

PARAMS = {'area': 18}
ANSWER = 1.5 * sqrt(10)
TOL = 1e-6
VARIANTS = [{'area': 72}]


def solve(area=18):
    return sqrt(area * 5 / 4)


def check(area=18):
    side = sqrt(area)
    lo, hi = 0.0, side / 2
    def way(x):
        return hypot(x, side / 2) + hypot(side / 2 - x, side / 2)
    for _ in range(200):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (lo, b) if way(a) < way(b) else (a, hi)
    return way(lo)

