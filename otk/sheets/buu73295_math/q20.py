"""ข้อ 16 (digest 20) — the average of f = 2x + 1 on [1, b] (b = 4): (1/(b − 1))∫₁ᵇ(2x + 1)dx = b + 2 = 6, reached where 2c + 1 = 6,
c = 5/2.

The answer is (average, c). ``check`` integrates by Gauss quadrature and finds c by bisection.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"b": 4.0}
ANSWER = (6.0, 2.5)
VARIANTS = [{"b": 2.0}, {"b": 10.0}, {"b": 1.5}]
TOL = 1e-9


def solve(b=4.0):
    return (b + 2, (b + 1) / 2)


def check(b=4.0):
    av = gauss(lambda x: 2 * x + 1, 1.0, b) / (b - 1)
    lo, hi = 1.0, b
    for _ in range(200):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if 2 * mid + 1 < av else (lo, mid)
    return (av, (lo + hi) / 2)
