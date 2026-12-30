"""ข้อ 5 — Only place 4 lies on both circles.

``check`` uses the lists of the places on each circle; c lists the places in the figure."""
from math import dist, hypot

PARAMS = {'c': [(1862, 199), (2059, 166), (2284, 221), (2232, 371), (2188, 497), (1798, 406)]}
ANSWER = 4
VARIANTS = [{'c': [(2059, 166), (2284, 221), (2232, 371), (2188, 497), (1798, 406), (1862, 199)]}]


def solve(c=[(1862, 199), (2059, 166), (2284, 221), (2232, 371), (2188, 497), (1798, 406)]):
    a, b = (2151, 265), (2018, 354)
    good = [k for k, (x, y) in enumerate(c, 1) if abs(hypot(x - a[0], y - a[1]) - 135) < 10 and abs(hypot(x - b[0], y - b[1]) - 220) < 10]
    assert len(good) == 1
    return good[0]


def check(c=[(1862, 199), (2059, 166), (2284, 221), (2232, 371), (2188, 497), (1798, 406)]):
    def near(p, r):
        return {k for k, t in enumerate(c, 1) if 0.92 < dist(p, t) / r < 1.08}


    both = near((2151, 265), 135) & near((2018, 354), 220)
    return both.pop() if len(both) == 1 else None

