"""ข้อ 34 — z₂ = 1 − 2i, 5z₁ = 5 − 2 + 4i = 3 + 4i, |z₁| = 1 and |5/z₁| = 5.

``bar`` is z̄₂ as (real, imaginary). ``check`` uses complex numbers."""
import math

PARAMS = {'bar': (1, 2)}
ANSWER = 5
VARIANTS = [{'bar': (0, 0)}, {'bar': (4, 2)}, {'bar': (-1, 1)}]


def solve(bar):
    return 25 / math.hypot(5 - 2 * bar[0], 2 * bar[1])


def check(bar):
    z2 = complex(*bar).conjugate()
    return abs(5 * ((5 - 2 * z2) / 5) ** -1)
