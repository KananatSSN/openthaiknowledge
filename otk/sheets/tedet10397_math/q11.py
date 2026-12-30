"""ข้อ 11 — 180 = 6 · 30.

``check`` tries the number; n is the first number."""
PARAMS = {'n': 175}
ANSWER = 5
VARIANTS = [{'n': 176}]


def solve(n=175):
    return -n % 6


def check(n=175):
    return next(x for x in range(1, 7) if (n + x) % 6 == 0)

