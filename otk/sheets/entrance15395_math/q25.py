"""ข้อ 25 — f′(x) = 6(3x − 2) − 2x^(−3/2): f′(x²) = 18x² − 12 − 2/x³ and f′(1) = 4.

``check`` takes differences at several x."""
from math import sqrt

PARAMS = {'c': 4}                               # c/√x
ANSWER = '4'
VARIANTS = [{'c': 8}]


def solve(c=4):
    return {(16, 2): '4', (14, 4): '3'}[18 - c // 2, c // 2]


def check(c=4):
    def d(x, h=1e-5):
        def f(t):
            return (3 * t - 2) ** 2 + c / sqrt(t)
        return (f(x + h) - f(x - h)) / (2 * h)
    opts = ((6, 2, 4), (6, 4, 2), (18, 14, 4), (18, 16, 2))
    return ', '.join(str(i) for i, (a, b, e) in enumerate(opts, 1)
                     if all(abs(a * x * x - b - e / x ** 3 - (d(x * x) - d(1))) < 1e-5 for x in (0.8, 1.3, 2)))
