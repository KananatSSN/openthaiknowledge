"""ข้อ 18 — 2(1 − x)² − 1 = x² gives x = 2 ± √3, but |1 − x| ≤ 1 leaves 2 − √3 only.

``check`` bisects on 0 ≤ x ≤ 2."""
from math import acos, cos, sqrt

PARAMS = {'c': 0}                               # … = x² + c
ANSWER = '2'
VARIANTS = [{'c': -1}]


def _pick(r):
    opts = ([2 + sqrt(3)], [2 - sqrt(3)], [2 - sqrt(3), 2 + sqrt(3)])
    return ', '.join(str(i) for i, o in enumerate(opts, 1)
                     if len(o) == len(r) and all(abs(a - b) < 1e-9 for a, b in zip(o, sorted(r)))) or '4'


def solve(c=0):
    d = sqrt(16 - 4 * (1 - c))
    return _pick([x for x in ((4 - d) / 2, (4 + d) / 2) if 0 <= x <= 2])


def check(c=0):
    def g(x):
        return cos(2 * acos(1 - x)) - x * x - c
    r = []
    for k in range(499):
        a, b = 2 * (k + 0.3) / 500, 2 * (k + 1.3) / 500
        if g(a) * g(b) < 0:
            for _ in range(80):
                m = (a + b) / 2
                a, b = (a, m) if g(a) * g(m) <= 0 else (m, b)
            r.append(a)
    return _pick(r)
