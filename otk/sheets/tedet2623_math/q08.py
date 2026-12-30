"""ข้อ 8 — 7 · 8 = 56.

``check`` tries the digits; n and r are the divisor and the result."""
PARAMS = {'n': 8, 'r': 7}
ANSWER = 6
VARIANTS = [{'n': 9, 'r': 6}]


def solve(n=8, r=7):
    return n * r - 50


def check(n=8, r=7):
    return next(v for v in range(10) if divmod(50 + v, n) == (r, 0))

