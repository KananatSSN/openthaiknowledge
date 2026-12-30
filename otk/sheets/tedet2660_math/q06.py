"""ข้อ 6 — 8 − 2.

``check`` tries the numbers; n is the 16."""
PARAMS = {'n': 16}
ANSWER = 6
VARIANTS = [{'n': 22}]


def solve(n=16):
    return n // 2 - 2


def check(n=16):
    return next(v for v in range(n) if 2 * (v + 2) == n)

