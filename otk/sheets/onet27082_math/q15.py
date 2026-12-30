"""ข้อ 15 — The triplets are (84 − 45)/3 = 13; sorted 9, 10, 12, 13, 13, 13, 14 the middle is 13.

``check`` tries the ages; m is the 12."""
from statistics import median

PARAMS = {'m': 12}
ANSWER = 13
VARIANTS = [{'m': 9}]


def solve(m=12):
    t = (7 * m - 45) // 3
    return sorted([9, 12, 10, 14, t, t, t])[3]


def check(m=12):
    t = next(k for k in range(100) if 9 + 12 + 10 + 14 + 3 * k == 7 * m)
    return median([9, 12, 10, 14] + [t] * 3)

