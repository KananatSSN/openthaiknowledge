"""ข้อ 13 — 18 pupils: 8, 6 and 4.

``check`` tries the numbers; n is the number of pupils."""
PARAMS = {'n': 30}
ANSWER = 8
VARIANTS = [{'n': 33}]


def solve(n=30):
    return (n - 8 - 4 + 2 + 4) // 3


def check(n=30):
    return next(w for w in range(4, n) if w + (w - 2) + (w - 4) + 8 + 4 == n)

