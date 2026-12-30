"""ข้อ 12 — 51 − 44.

``check`` tries the numbers; w is the number of wheels."""
PARAMS = {'w': 44}
ANSWER = 7
VARIANTS = [{'w': 41}]


def solve(w=44):
    return 3 * 17 - w


def check(w=44):
    return next(t for t in range(18) if 2 * t + 3 * (17 - t) == w)

