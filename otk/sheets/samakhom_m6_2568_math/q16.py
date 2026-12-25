"""ข้อ 16 — p(t) = ½ gives 2ᵗ = 3; two months later 2ᵗ = 12 and the chance of a male is 2/(12 + 1) = 2/13: 213.

``months`` is the 2. ``check`` finds the age by bisection."""
from fractions import Fraction

PARAMS = {'months': 2}
ANSWER = 213
VARIANTS = [{'months': 1}, {'months': 3}, {'months': 5}]


def solve(months):
    male = Fraction(2, 3 * 2 ** months + 1)
    return 100 * male.numerator + male.denominator


def check(months):
    p = lambda t: (2 ** t - 1) / (2 ** t + 1)
    lo, hi = 0.0, 10.0
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if p(t) < 0.5 else (lo, t)
    male = Fraction(1 - p(lo + months)).limit_denominator(1000)
    return 100 * male.numerator + male.denominator
