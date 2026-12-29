"""ข้อ 36 — y′ = x² − 2x + 2 = 2 at x = 0 and 2, with y = 4/3 and 4; the normals have slope −1/2.

``check`` finds the points by bisection and tests the options."""
from math import sqrt

PARAMS = {'m': 2}                               # the slope of the given line
ANSWER = '1'
VARIANTS = [{'m': 5}]
_O = (((3, 6, -8), (1, 2, -10)), ((3, 6, -14), (1, 2, -8)), ((6, 3, -4), (2, 1, -8)))


def _pick(X, m):
    P = [(x, (x ** 3 - 3 * x * x + 6 * x + 4) / 3) for x in sorted(X)]
    return ', '.join(str(i) for i, o in enumerate(_O, 1)
                     if all(abs(a * x + b * y + c) < 1e-6 and abs(-a / b * m + 1) < 1e-9 for (x, y), (a, b, c) in zip(P, o))) or '4'


def solve(m=2):
    d = sqrt(m - 1)                             # (x − 1)² = m − 1
    return _pick([1 - d, 1 + d], m)


def check(m=2):
    def g(x):
        return (3 * x * x - 6 * x + 6) / 3 - m
    X = []
    for k in range(-50, 50):
        a, b = (k + 0.3) / 5, (k + 1.3) / 5
        if g(a) * g(b) < 0:
            for _ in range(80):
                c = (a + b) / 2
                a, b = (a, c) if g(a) * g(c) <= 0 else (c, b)
            X.append(a)
    return _pick(X, m) if len(X) == 2 else None
