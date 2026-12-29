"""ข้อ 11 — c² = 36 − 20 = 16: (1 ± 4, −2).

``check`` tests the options with points of the ellipse."""
from math import cos, hypot, sin, sqrt

PARAMS = {'b2': 20}
ANSWER = '3'
VARIANTS = [{'b2': 0.0001}]
_O = (((-5, -2), (7, -2)), ((-4, -2), (4, -2)), ((-3, -2), (5, -2)), ((-3, 2), (5, 2)))


def solve(b2=20):
    c = sqrt(36 - b2)
    return ', '.join(str(i) for i, (f, g) in enumerate(_O, 1) if abs(f[0] - 1 + c) + abs(g[0] - 1 - c) < 1e-4 and f[1] == g[1] == -2) or '5'


def check(b2=20):
    P = [(1 + 6 * cos(t / 5), -2 + sqrt(b2) * sin(t / 5)) for t in range(32)]
    ok = []
    for i, (f, g) in enumerate(_O, 1):
        if all(abs(hypot(x - f[0], y - f[1]) + hypot(x - g[0], y - g[1]) - 12) < 1e-4 for x, y in P):
            ok.append(str(i))
    return ', '.join(ok) or '5'
