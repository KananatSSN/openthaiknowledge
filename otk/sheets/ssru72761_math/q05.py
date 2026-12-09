"""ข้อ 5 — lim (n² + 5)/(n + 5) = +∞ (numerator of higher degree, positive leading coefficients).

A proof by definition; the answer records the limit. ``solve`` compares degrees (``_ana``); ``check`` evaluates far out.
"""

from ._ana import limit_at_infinity, numeric_at_infinity, poly

PARAMS = {"num": (1, 0, 5), "den": (1, 5)}
ANSWER = "+inf"
VARIANTS = [{"num": (-1, 0, 5)}, {"num": (3, 2)}, {"den": (2, 0, 0, 1)}]
TOL = 1e-6


def solve(num=(1, 0, 5), den=(1, 5)):
    return limit_at_infinity(num, den)


def check(num=(1, 0, 5), den=(1, 5)):
    return numeric_at_infinity(lambda n: poly(num, n) / poly(den, n))
