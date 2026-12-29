"""ข้อ 33 — F = tan² x, and the least a with tan² a ≤ 1 is −π/4.

``check`` adds the series up and halves for a."""
from math import pi, sin

PARAMS = {'top': 1}
ANSWER = 1
TOL = 1e-6
VARIANTS = [{'top': 3}, {'top': 0.25}]


def solve(top=1):
    return top


def check(top=1):
    def series(x):
        return sum(sin(x) ** (2 * k) for k in range(1, 400))
    lo, hi = -pi / 2 + 1e-3, 0.0                # too big at lo, small enough at hi
    for _ in range(60):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if series(m) > top else (lo, m)
    return series(hi)
