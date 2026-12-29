"""ข้อ 38 — Median 1 and mean 1.25 turn negative; the spread grows |a| times, so 3 is wrong.

``check`` computes the four measures."""
from math import sqrt

PARAMS = {'a': -2}
ANSWER = '3'
VARIANTS = [{'a': 0.5}]


def solve(a=-2):
    if a < -1:
        return '3'
    return '4' if 0 < a < 1 else None           # same coefficient, everything else smaller


def check(a=-2):
    X = [-2, 3, -2, -1, 6, 4, -5, 7]

    def measures(v):
        w, m = sorted(v), sum(v) / 8
        return ((w[3] + w[4]) / 2, m, sqrt(sum((x - m) ** 2 for x in v) / 8), sum(abs(x - m) for x in v) / 8 / m)
    t = [p > q + 1e-12 for p, q in zip(measures(X), measures([a * x for x in X]))]
    return ', '.join(str(i) for i, v in enumerate(t, 1) if not v)
