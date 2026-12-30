"""ข้อ 6 — 176 + 211.

``check`` tries the numbers; g is the 176."""
PARAMS = {'g': 176}
ANSWER = 387
VARIANTS = [{'g': 154}]


def solve(g=176):
    return g + 211


def check(g=176):
    return next(v for v in range(1000) if v - g == 211)

