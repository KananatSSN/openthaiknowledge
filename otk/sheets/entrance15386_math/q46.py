"""ข้อ 46 — f = (x − 1)(x − 2)(2x − 1).

``check`` uses the fourth difference: f(−2) − 4f(−1) + 6f(0) − 4f(1) + f(2) = 0 for a cubic."""
from fractions import Fraction as F

PARAMS = {'m1': -18, 'p3': 10}
ANSWER = -60
VARIANTS = [{'m1': -12}, {'p3': 4}]


def solve(m1=-18, p3=10):
    # (x − 1)(x − 2)(mx + n): −m + n = m1/6 and 3m + n = p3/2
    m = (F(p3, 2) - F(m1, 6)) / 4
    return 12 * (-2 * m + F(m1, 6) + m)


def check(m1=-18, p3=10):
    # over −1 … 3: f(−1) − 4f(0) + 6f(1) − 4f(2) + f(3) = 0 gives f(0) first
    f0 = F(m1 + p3, 4)
    return 4 * F(m1) - 6 * f0
