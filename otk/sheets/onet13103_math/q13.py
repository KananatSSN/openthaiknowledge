"""ข้อ 13 — 600 men, and 2/5 of them are 240.

``check`` tries the numbers; n is the 1500."""
PARAMS = {'n': 1500}
ANSWER = 240
VARIANTS = [{'n': 2000}]


def solve(n=1500):
    return n * 4 // 25


def check(n=1500):
    men = next(m for m in range(n) if 3 * m == 2 * (n - m))
    return next(k for k in range(men) if 3 * k == 2 * (men - k))

