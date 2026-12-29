"""ข้อ 45 — s(1 − 2x) = |−2| k.

``check`` changes a set of ten numbers."""
from math import sqrt

PARAMS = {'m': -2}                              # y = 1 + mx
ANSWER = '2'
VARIANTS = [{'m': -1}]


def solve(m=-2):
    return {1: '1', 2: '2'}[abs(m)]


def check(m=-2):
    def s(x):
        c = sum(x) / len(x)
        return sqrt(sum((v - c) ** 2 for v in x) / len(x))
    ok = {'1', '2', '3', '4'}
    for f in (0.05, 0.1):
        x = [f * v for v in (1, 1, 2, 3, 3, 4, 5, 6, 7, 8)]
        k, y = s(x), s([1 + m * v for v in x])
        for i, v in enumerate((k, 2 * k, 1 - 2 * k, sqrt(max(0, 1 - 4 * k * k))), 1):
            if abs(v - y) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or '5'
