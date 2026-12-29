"""ข้อ 17 — Turning the signs and adding 1 keeps every distance from the mean: P.

``check`` tests data."""
from math import sqrt

PARAMS = {'m': -1}                              # 1 + mx
ANSWER = '1'
VARIANTS = [{'m': -2}]


def solve(m=-1):
    return '1' if abs(m) == 1 else '5'


def check(m=-1):
    def s(x):
        c = sum(x) / 4
        return sqrt(sum((v - c) ** 2 for v in x) / 4)
    ok = {'1', '2', '3', '4'}
    for x in ((0.1, 0.2, 0.4, 0.9), (0.3, 0.3, 0.6, 1.5)):
        p, q = s(x), s([1 + m * v for v in x])
        for i, v in enumerate((p, 1 - sqrt(p), sqrt(1 - p), 1 - p), 1):
            if abs(v - q) > 1e-9:
                ok.discard(str(i))
    return ', '.join(sorted(ok)) or '5'
