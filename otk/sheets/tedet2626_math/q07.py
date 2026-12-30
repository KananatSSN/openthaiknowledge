"""ข้อ 7 — 6 · 3 + 2.

``check`` tries the numbers of rings; n is the 6 times."""
PARAMS = {'n': 6}
ANSWER = 20
VARIANTS = [{'n': 8}]


def solve(n=6):
    return 3 * n + 2


def check(n=6):
    return next(v for v in range(200) if divmod(v, 3) == (n, 2))

