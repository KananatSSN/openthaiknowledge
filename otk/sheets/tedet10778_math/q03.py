"""ข้อ 3 — AB = 10 and BC = 4.

``check`` tries the place of C; n is AN = 12."""
PARAMS = {'n': 12}
ANSWER = 14
VARIANTS = [{'n': 13}]


def solve(n=12):
    return 10 + 2 * (n - 10)


def check(n=12):
    return next(c for c in range(10, 100) if 10 + c == 2 * n)

