"""ข้อ 17 — 2y + 16 = 26 gives y = 5.

``check`` tries y; n is the 26."""
PARAMS = {'n': 26}
ANSWER = 5
VARIANTS = [{'n': 34}]


def solve(n=26):
    return (n - 16) // 2


def check(n=26):
    return next(y for y in range(100) if 2 * y + 4 * 4 == n)

