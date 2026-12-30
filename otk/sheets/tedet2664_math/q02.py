"""ข้อ 2 — The tens digit of 6308.

``check`` tries the digits; n is the number."""
PARAMS = {'n': 6308}
ANSWER = 0
VARIANTS = [{'n': 6358}]


def solve(n=6308):
    return n // 10 % 10


def check(n=6308):
    return next(d for d in range(10) if n - 10 * d == n // 100 * 100 + n % 10)

