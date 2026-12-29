"""ข้อ 19 — With t = sin⁻¹ a the left side is 4t, so t = π/12.

``check`` bisects for a."""
from math import asin, pi, sqrt

PARAMS = {'v': pi / 3}
ANSWER = '3'
VARIANTS = [{'v': -pi / 3}]


def _pick(t):
    return next(str(i) for i, (a, b) in enumerate(((-2, -1), (-1, 0), (0, 1), (1, 2)), 1) if a * pi / 4 < t < b * pi / 4)


def solve(v=pi / 3):
    return _pick(v / 4)


def check(v=pi / 3):
    def g(a):
        return 2 * asin(a) + asin(max(-1, min(1, 2 * a * sqrt(1 - a * a)))) - v
    r = []
    for k in range(-499, 499):
        x, y = (k + 0.3) / 500, (k + 1.3) / 500
        if g(x) * g(y) < 0:
            for _ in range(80):
                m = (x + y) / 2
                x, y = (x, m) if g(x) * g(m) <= 0 else (m, y)
            r.append(asin(x))
    return _pick(r[0]) if len(r) == 1 else None
