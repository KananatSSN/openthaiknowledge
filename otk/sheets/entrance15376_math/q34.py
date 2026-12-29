"""ข้อ 34 — the mean is the mean deviation over its coefficient, 14.4/1.2 = 12; then s² = Σx²/n − 12².

``check`` finds the mean and s by trying tenths."""
from math import sqrt

PARAMS = {'coef': 1.2, 'md': 14.4, 'n': 10, 'sq': 1530}
ANSWER = 3
VARIANTS = [{'sq': 1600}, {'sq': 1690}]


def solve(coef=1.2, md=14.4, n=10, sq=1530):
    mean = md / coef
    return sqrt(sq / n - mean * mean)


def check(coef=1.2, md=14.4, n=10, sq=1530):
    mean = next(k / 10 for k in range(1, 2000) if abs(k / 10 * coef - md) < 1e-9)
    return next(s / 10 for s in range(2000) if abs(n * ((s / 10) ** 2 + mean ** 2) - sq) < 1e-6)
