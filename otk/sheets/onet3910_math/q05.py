"""ข้อ 5 — 9.45/7 = 1.35.

``check`` tries the lengths in cm; n is the 9.7."""
PARAMS = {'n': 9.7}
ANSWER = 1.35
TOL = 1e-09
VARIANTS = [{'n': 9.35}]


def solve(n=9.7):
    return round((n - 0.25) / 7, 9)


def check(n=9.7):
    return next(k / 100 for k in range(1, 1000) if 7 * k + 25 == round(100 * n))

