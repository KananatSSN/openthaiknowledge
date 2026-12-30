"""ข้อ 2 — 16.8/6 = 2.8.

``check`` tries the bottles in tenths; a is the 4.5."""
PARAMS = {'a': 4.5}
ANSWER = 2.8
TOL = 1e-09
VARIANTS = [{'a': 5.7}]


def solve(a=4.5):
    return round((12.3 + a) / 6, 9)


def check(a=4.5):
    return next(k / 10 for k in range(1, 1000) if 6 * k == 123 + round(10 * a))

