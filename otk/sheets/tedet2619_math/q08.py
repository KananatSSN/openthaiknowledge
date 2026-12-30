"""ข้อ 8 — 13 · 6.

``check`` tries the numbers; g is the 13 groups."""
PARAMS = {'g': 13}
ANSWER = 78
VARIANTS = [{'g': 14}]


def solve(g=13):
    return g * 6


def check(g=13):
    return next(v for v in range(500) if v % 6 == 0 and v // 6 == g)

