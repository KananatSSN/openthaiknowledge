"""ข้อ 14 — 20 pupils cycle or walk, one in four of them cycles.

``check`` tries the numbers; n is the number of pupils."""
PARAMS = {'n': 40}
ANSWER = 5
VARIANTS = [{'n': 50}]


def solve(n=40):
    return (n - 12 - n // 5) // 4


def check(n=40):
    return next(b for b in range(n) if 60 + n + 5 * (b + 3 * b) == 5 * n)

