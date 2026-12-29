"""ข้อ 25 — f(3) − f(0) = ∫₀¹(x² + ax)dx + ∫₁³(x² + a)dx = 9 + 5a/2 = −1, so a = −4.

f(0) = f0 and f(T) = fT with T > 1. ``check`` integrates f′ with Simpson's rule at two values of a."""
from fractions import Fraction

PARAMS = {'f0': 10, 'fT': 9, 'T': 3}
ANSWER = -4
VARIANTS = [{'fT': 24}, {'T': 2}, {'f0': 1, 'fT': 40, 'T': 4}]


def solve(f0=10, fT=9, T=3):
    return (fT - f0 - Fraction(T ** 3, 3)) / (Fraction(1, 2) + T - 1)


def check(f0=10, fT=9, T=3):
    def simpson(g, lo, hi):
        return Fraction(hi - lo, 6) * (g(lo) + 4 * g(Fraction(lo + hi, 2)) + g(hi))

    def rise(a):
        return simpson(lambda x: x * x + a * x, 0, 1) + simpson(lambda x: x * x + a, 1, T)

    r0, r1 = rise(0), rise(1)                    # the rise is linear in a
    return (fT - f0 - r0) / (r1 - r0)
