"""ข้อ 1.2 — ∫₀² ax dx = 2a = T (T = 100): a = 50.

The answer is a. ``check`` integrates x by Gauss quadrature.
"""

from otk.sheets._shared.calculus import gauss

PARAMS = {"T": 100.0}
ANSWER = 50.0
VARIANTS = [{"T": 1.0}, {"T": -6.0}, {"T": 7.0}]
TOL = 1e-12


def solve(T=100.0):
    return T / 2


def check(T=100.0):
    return T / gauss(lambda x: x, 0.0, 2.0)
