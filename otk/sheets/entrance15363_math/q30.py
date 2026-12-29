"""ข้อ 30 — the area above less the area below is the integral, a³/3 − 7a = 2a, so a² = 27.

``check`` measures both areas in thin strips and halves for a."""
from math import sqrt

PARAMS = {'k': 7, 'm': 2}
ANSWER = 5.196152422706632
TOL = 1e-5
VARIANTS = [{'m': 5}, {'k': 3, 'm': 0}]


def solve(k=7, m=2):
    return sqrt(3 * (k + m))


def check(k=7, m=2):
    def strips(a, b, n=400):
        w = (b - a) / n
        return sum(abs((a + (i + 0.5) * w) ** 2 - k) for i in range(n)) * w
    root = sqrt(k)
    lo, hi = root, 20.0
    for _ in range(60):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if strips(root, a) - strips(0, root) < m * a else (lo, a)
    return lo
