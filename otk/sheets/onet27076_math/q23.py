"""ข้อ 23 — The sixth number is 30 − 29 = 1; sorted 1, 1, 2, 4, 10, 12 with the median 3.

``check`` tries the sixth number; m is the mean."""
from statistics import median

PARAMS = {'m': 5}
ANSWER = 3
VARIANTS = [{'m': 6}]


def solve(m=5):
    v = sorted([4, 12, 1, 10, 2, 6 * m - 29])
    return (v[2] + v[3]) / 2


def check(m=5):
    x = next(k for k in range(1, 200) if (4 + 12 + 1 + 10 + 2 + k) / 6 == m)
    return median([4, 12, 1, 10, 2, x])

