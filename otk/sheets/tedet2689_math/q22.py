"""ข้อ 22 — 24 · 4 − 66 = 30 legs too many.

``check`` tries the numbers; g is the number of legs."""
PARAMS = {'g': 66}
ANSWER = 15
VARIANTS = [{'g': 74}]


def solve(g=66):
    return (24 * 4 - g) // 2


def check(g=66):
    return next(c for c in range(25) if 2 * c + 4 * (24 - c) == g)

