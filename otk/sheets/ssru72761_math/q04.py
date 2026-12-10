"""ข้อ 4 — lim (6n² + 8)/(2n² + 5) = 6/2 = 3 (equal degrees: the ratio of leading coefficients).

A proof by definition; the answer records the limit. ``solve`` compares degrees (``_ana``); ``check`` evaluates far out.
"""

from ._ana import limit_at_infinity, numeric_at_infinity, poly

PARAMS = {"num": (6, 0, 8), "den": (2, 0, 5)}
ANSWER = 3.0
VARIANTS = [{"num": (1, 0, 0)}, {"num": (5, 1)}, {"den": (3, -7, 1)}]
TOL = 1e-6


def solve(num=(6, 0, 8), den=(2, 0, 5)):
    return limit_at_infinity(num, den)


def check(num=(6, 0, 8), den=(2, 0, 5)):
    return numeric_at_infinity(lambda n: poly(num, n) / poly(den, n))
