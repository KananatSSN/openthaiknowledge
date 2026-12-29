"""ข้อ 21 — y² = 4px through (2, −4) has p = 2, and (2, 0) is 12/√10 from the line.

``check`` finds the focus from equal distances, then the nearest point of the line."""
from math import hypot

PARAMS = {'pt': (2, -4)}
ANSWER = 3.794733192202055
VARIANTS = [{'pt': (-4, -2)}, {'pt': (-1, -3)}]


def solve(pt=(2, -4)):
    p = pt[1] ** 2 / (4 * pt[0])
    return abs(p + 10) / 10 ** 0.5


def check(pt=(2, -4)):
    # the distance to (p, 0) equals the distance to x = −p
    p = next(k / 16 for k in range(-1600, 1601) if k and abs(hypot(pt[0] - k / 16, pt[1]) - abs(pt[0] + k / 16)) < 1e-9)
    lo, hi = -100.0, 100.0
    for _ in range(300):
        a, b = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        # points (−10 − 3t, t) of the line
        lo, hi = (lo, b) if hypot(p + 10 + 3 * a, a) < hypot(p + 10 + 3 * b, b) else (a, hi)
    return hypot(p + 10 + 3 * lo, lo)
