"""ข้อ 32 — x² log 3 + 5x(x − 1) log 3 = 0 gives x = 0 or 5/6.

``check`` finds the roots of the determinant by sign changes."""
from math import log10

PARAMS = {'k': 5}                               # the entry −kx
ANSWER = '1'
VARIANTS = [{'k': -2}, {'k': -0.5}]


def _pick(s):
    said = (lambda x: 0 <= x <= 1, lambda x: x == 0 or x > 1, lambda x: -1 <= x <= 0, lambda x: x < -1 or x == 0)
    return ', '.join(str(i) for i, f in enumerate(said, 1) if all(map(f, s)))


def solve(k=5):
    return _pick([0, k / (1 + k)])


def check(k=5):
    def det(x):
        return x * log10(3) * x + k * x * (x - 1) * log10(3)
    out, n = [], 97
    for i in range(-5 * n, 5 * n):
        lo, hi = i / n + 0.003, (i + 1) / n + 0.003
        if det(lo) * det(hi) < 0:
            up = det(hi) > 0
            for _ in range(200):
                m = (lo + hi) / 2
                if (det(m) > 0) == up:
                    hi = m
                else:
                    lo = m
            out.append(round(lo, 9) + 0.0)
    assert len(out) == 2
    return _pick(out)
