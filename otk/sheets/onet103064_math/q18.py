"""ข้อ 18 — 10 · 24/2 = 120 = 10 · 12.

``check`` tries the side; b is the 24."""
PARAMS = {'b': 24}
ANSWER = 12
VARIANTS = [{'b': 30}]


def solve(b=24):
    return b // 2


def check(b=24):
    return next(k for k in range(1, 100) if 2 * 10 * k == 10 * b)

