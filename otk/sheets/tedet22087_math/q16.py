"""ข้อ 16 — 130 − 2 · 50.

``check`` tries the number of tricycles; w is the number of wheels."""
PARAMS = {'w': 130}
ANSWER = 30
VARIANTS = [{'w': 125}]


def solve(w=130):
    return w - 2 * 50


def check(w=130):
    return next(t for t in range(51) if 3 * t + 2 * (50 - t) == w)

