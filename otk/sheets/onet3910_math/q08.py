"""ข้อ 8 — 15000 · 3/5 = 9000.

``check`` tries the numbers in thousands; s is the 15000."""
PARAMS = {'s': 15000}
ANSWER = 9000
VARIANTS = [{'s': 25000}]


def solve(s=15000):
    return s * 3 // 5


def check(s=15000):
    return next(k for k in range(0, s + 1, 1000) if 5 * k == 3 * s)

