"""ข้อ 11 — 25,500 − 24,600.

``check`` tries the weights; w is the 24,600 g."""
PARAMS = {'w': 24600}
ANSWER = 900
VARIANTS = [{'w': 24800}]


def solve(w=24600):
    return 25 * 1000 + 500 - w


def check(w=24600):
    return next(b for b in range(0, 2000) if w + b == 25500)

