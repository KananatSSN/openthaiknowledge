"""ข้อ 5 — 4 · 38 − 32 − 27 − 52.

``check`` tries the weight; m is the mean 38."""
PARAMS = {'m': 38}
ANSWER = 41
VARIANTS = [{'m': 40}]


def solve(m=38):
    return 4 * m - 111


def check(m=38):
    pictures = ((3, 2), (2, 7), (5, 2))
    return next(c for c in range(500) if sum(10 * a + b for a, b in pictures) + c == 4 * m)

