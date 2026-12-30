"""ข้อ 18 — The radius is 1, so the area is 4 · 2 − 2 · 3.14 = 1.72.

``check`` takes four corner pieces of each square; d is the distance of the centres."""
PARAMS = {'d': 2}
ANSWER = 1.72
TOL = 1e-9
VARIANTS = [{'d': 4}]


def solve(d=2):
    r = d / 2
    return 4 * r * 2 * r - 2 * 3.14 * r * r


def check(d=2):
    r = d / 2
    corner = r * r - 3.14 * r * r / 4
    return 8 * corner

