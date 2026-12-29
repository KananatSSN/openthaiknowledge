"""ข้อ 8 — the 75th percentile of room ก is place 30, the top of 21–30, so 30.5; 38 of the 50 in room ข are below it.

``check`` shares each class out evenly and counts."""
from fractions import Fraction as F

PARAMS = {'a': (3, 9, 18, 5, 5), 'b': (4, 14, 20, 7, 5), 'p': 75}
ANSWER = 76
VARIANTS = [{'p': 30}, {'p': 50}]


def solve(a=(3, 9, 18, 5, 5), b=(4, 14, 20, 7, 5), p=75):
    need, below = F(sum(a) * p, 100), F(0)
    for f, g in zip(a, b):
        if need <= f:
            return 100 * (below + g * need / f) / sum(b)
        need, below = need - f, below + g


def check(a=(3, 9, 18, 5, 5), b=(4, 14, 20, 7, 5), p=75):
    def under(freq, x):
        return sum(f * min(max((x - 0.5 - 10 * i) / 10, 0), 1) for i, f in enumerate(freq))
    lo, hi = 0.5, 50.5
    for _ in range(100):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 100 * under(a, x) < p * sum(a) else (lo, x)
    return 100 * under(b, lo) / sum(b)
