"""ข้อ 8 — lim (x → 2) 5x/(x² + 1) = 10/5 = 2 (continuous at 2).

A proof by ε–δ; the answer records the limit. ``solve`` evaluates the rational function exactly at x₀ (``_ana``); ``check`` reads it
off from both sides numerically.
"""

from ._ana import limit_at_point, numeric_at_point, poly

PARAMS = {"num": (5, 0), "den": (1, 0, 1), "x0": 2}
ANSWER = 2.0
VARIANTS = [{"x0": 0}, {"x0": -3}, {"num": (1, 1, 1), "x0": 1}]
TOL = 1e-6


def solve(num=(5, 0), den=(1, 0, 1), x0=2):
    return limit_at_point(num, den, x0)


def check(num=(5, 0), den=(1, 0, 1), x0=2):
    return numeric_at_point(lambda x: poly(num, x) / poly(den, x), x0)
