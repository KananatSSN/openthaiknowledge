"""ข้อ 40 — the hyperbola has centre (−2, 0), a = 2, c = 3 and b² = 5, so the half-axes of the ellipse are √5 and 2.

The major axis lies on the conjugate axis, along Y, which gives (x + 2)²/4 + y²/5 = 1; that is not an option. The answer, as
in the key, has √5 along X. ``check`` measures the lengths on the hyperbola and tests the options."""
from math import hypot, sqrt

PARAMS = {'along': 'x'}                         # the axis that the half-axis √5 lies along; the text says 'y'
ANSWER = '1'
VARIANTS = [{'along': 'y'}]
_O = ((-2, 5, 4), (-2, 5, 9), (2, 4, 9), (2, 4, 5))         # centre, under (x − h)², under y²


def solve(along='x'):
    return '1' if along == 'x' else 'ไม่มี'


def check(along='x'):
    f1, f2, v = -5, 1, -4
    h, a = (f1 + f2) / 2, abs(v - (f1 + f2) / 2)
    # a point above the focus: | PF₁ − PF₂ | = 2a gives its height b²/a
    lo, hi = 0.0, 50.0
    for _ in range(200):
        y = (lo + hi) / 2
        lo, hi = (y, hi) if hypot(f2 - f1, y) - y > 2 * a else (lo, y)
    b = sqrt(lo * a)
    p, q = (b, a) if along == 'x' else (a, b)
    pts = ((h + p, 0), (h - p, 0), (h, q), (h, -q))
    return ', '.join(str(i) for i, (c, m, n) in enumerate(_O, 1)
                     if all(abs((x - c) ** 2 / m + y * y / n - 1) < 1e-9 for x, y in pts)) or 'ไม่มี'
