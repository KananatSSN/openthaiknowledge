"""ข้อ 19 — x²/4 + y²/25 = 1: the long axis is on the Y axis and c² = 25 − 4 = 21.

``check`` tests the vertices, and the distances to the foci."""
from math import hypot, sqrt

PARAMS = {'p': 25, 'q': 4}                      # px² + qy² = 100
ANSWER = '4'
VARIANTS = [{'p': 4, 'q': 25}]
_c = sqrt(21)
_O = (((5, 0), (-5, 0), (_c, 0), (-_c, 0)), ((5, 3), (-5, 3), (_c, 3), (-_c, 3)),
      ((1, 5), (1, -5), (1, _c), (1, -_c)), ((0, 5), (0, -5), (0, _c), (0, -_c)))


def solve(p=25, q=4):
    return '4' if p > q else '1'


def check(p=25, q=4):
    P = [(x, s * sqrt((100 - p * x * x) / q)) for x in (0, 0.5, 1, 1.9) for s in (1, -1)]
    ok = []
    for i, (v, w, f, g) in enumerate(_O, 1):
        if all(abs(p * x * x + q * y * y - 100) < 1e-9 for x, y in (v, w)) and \
                all(abs(hypot(x - f[0], y - f[1]) + hypot(x - g[0], y - g[1]) - 10) < 1e-9 for x, y in P):
            ok.append(str(i))
    return ', '.join(ok)
