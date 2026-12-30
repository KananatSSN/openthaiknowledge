"""ข้อ 3 — 4 · 13 − 44.

``check`` tries the number of triangles; s is the number of sides."""
PARAMS = {'s': 44}
ANSWER = 8
VARIANTS = [{'s': 46}]


def solve(s=44):
    return 4 * 13 - s


def check(s=44):
    return next(t for t in range(14) if 3 * t + 4 * (13 - t) == s)

