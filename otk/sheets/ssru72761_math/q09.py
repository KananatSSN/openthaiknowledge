"""ข้อ 9 — lim (x → 1⁻) x/(1 − x) = +∞ (numerator → 1 > 0, denominator → 0⁺).

A proof by definition; the answer records the limit. ``solve`` does the sign analysis at the pole (``_ana``); ``check`` evaluates
closer and closer on the given side.
"""

from ._ana import limit_at_point, numeric_at_point, poly

PARAMS = {"num": (1, 0), "den": (-1, 1), "x0": 1, "side": -1}
ANSWER = "+inf"
VARIANTS = [{"side": 1}, {"x0": 3}, {"num": (2,), "den": (1, 0, 0), "x0": 0}]
TOL = 1e-6


def solve(num=(1, 0), den=(-1, 1), x0=1, side=-1):
    return limit_at_point(num, den, x0, side)


def check(num=(1, 0), den=(-1, 1), x0=1, side=-1):
    return numeric_at_point(lambda x: poly(num, x) / poly(den, x), x0, side)
