"""ข้อ 26 — 4a² = 2(5a + 3) gives a = 3; f(3) = 54 and f(−3) = 81.

``check`` tries quarters for a."""
from fractions import Fraction as F

PARAMS = {'m': 5, 'n': 3}
ANSWER = 135
VARIANTS = [{'m': 6, 'n': 8}, {'m': 7, 'n': 4}]


def solve(m=5, n=3):
    # 2a² − ma − n = 0
    a = F(m + round((m * m + 8 * n) ** 0.5), 4)
    right = (m * a + n) * a if a > 2 else a ** 4
    return right + a ** 4


def check(m=5, n=3):
    a = next(F(k, 4) for k in range(1, 400) if 4 * F(k, 4) ** 2 == 2 * (m * F(k, 4) + n))

    def f(x):
        return a * a * x * x if x <= 2 else (m * a + n) * x
    return f(a) + f(-a)
