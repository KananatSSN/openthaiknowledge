"""ข้อ 17 — 2/m = 1/6 + 1/n gives (12 − m)(n + 6) = 72, so n + 6 is 8, 9, 12, 18, 24, 36 or 72: the sum of n is 137.

``check`` searches the pairs exactly; f is the 6."""
from fractions import Fraction

PARAMS = {'f': 6}
ANSWER = 137
VARIANTS = [{'f': 4}]


def solve(f=6):
    return sum(d - f for d in range(f + 1, 2 * f * f + 1) if 2 * f * f % d == 0)


def check(f=6):
    def star(a, b):
        return Fraction(1, b) - Fraction(1, a)
    return sum(n for n in range(1, 2 * f * f + 1) if any(star(f, m) == star(m, n) for m in range(1, 2 * f)))
