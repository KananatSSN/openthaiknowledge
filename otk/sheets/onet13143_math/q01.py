"""ข้อ 1 — Number 0 : 1 : 2 = 12 : 21 : 20 makes 53 parts of 8 eggs, so 20 − 12 = 8 parts are 64.

``check`` tries the numbers; n is the 424."""
PARAMS = {'n': 424}
ANSWER = 64
VARIANTS = [{'n': 318}]


def solve(n=424):
    return 8 * n // 53


def check(n=424):
    return next(5 * a // 3 - a for a in range(12, n, 12) if a + 7 * a // 4 + 5 * a // 3 == n)

