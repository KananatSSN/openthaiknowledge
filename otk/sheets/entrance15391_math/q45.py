"""ข้อ 45 — 2 sin x cos x (1 − √2 sin x cos x) = 0; sin 2x = √2 is impossible, so x = kπ/2: 9 values.

``check`` counts sign changes of the determinant."""
from math import cos, pi, sin, sqrt

PARAMS = {'m': 2}                               # −mπ ≤ x ≤ mπ
ANSWER = 9
VARIANTS = [{'m': 1}]


def solve(m=2):
    return 4 * m + 1


def check(m=2):
    def det(x):
        return 2 * sin(x) * cos(x) - 2 * sin(x) ** 2 * sqrt(2) * cos(x) ** 2
    n = 400 * m                                 # half-steps, so that no root is a grid point
    v = [det((k + 0.5) * pi / 400) for k in range(-n - 1, n + 1)]
    return sum(a * b < 0 for a, b in zip(v, v[1:]))
