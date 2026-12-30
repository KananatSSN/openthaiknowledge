"""ข้อ 2 — 6.8/4 = 1.7.

``check`` tries the bags in tenths; s is the 7.1."""
PARAMS = {'s': 7.1}
ANSWER = 1.7
TOL = 1e-09
VARIANTS = [{'s': 8.7}]


def solve(s=7.1):
    return round((s - 0.3) / 4, 9)


def check(s=7.1):
    return next(k / 10 for k in range(1000) if 4 * k + 3 == round(10 * s))

