"""ข้อ 10 — 4 · 88 − 259 = 93 is not enough.

``check`` tries the marks; m is the 88."""
PARAMS = {'m': 88}
ANSWER = 94
VARIANTS = [{'m': 85}]


def solve(m=88):
    return 4 * m - 259 + 1


def check(m=88):
    return next(x for x in range(101) if (83 + 87 + 89 + x) / 4 > m)

