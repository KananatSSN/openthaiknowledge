"""ข้อ 17 (digest 21) — f = c(x² + 1) on (0, L) (L = 3), 0 elsewhere, is a pdf when c∫₀ᴸ(x² + 1)dx = c(L³/3 + L) = 12c = 1: c = 1/12.

The answer is c. ``check`` integrates x² + 1 by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"L": 3.0}
ANSWER = 1 / 12
VARIANTS = [{"L": 1.0}, {"L": 2.0}, {"L": 6.0}]
TOL = 1e-12


def solve(L=3.0):
    return 1 / (L ** 3 / 3 + L)


def check(L=3.0):
    return 1 / gauss(lambda x: x * x + 1, 0.0, L)
