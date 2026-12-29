"""ข้อ 12 — The axis is x = 5, the vertex (5, 5/2), so the directrix is y = 2(5/2) + 1 = 6.

``check`` looks for the line as far from the vertex as the focus."""
PARAMS = {'fy': -1}
ANSWER = 6
VARIANTS = [{'fy': 1}]


def solve(fy=-1):
    return 5 - fy


def check(fy=-1):
    v = 5 / 2
    return next(k / 2 for k in range(-100, 101) if k / 2 != fy and abs(k / 2 - v) == abs(fy - v))
