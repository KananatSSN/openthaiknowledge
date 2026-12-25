"""ข้อ 28 — the denominator is (3x + 2)(x − 1) and x − 1 = (√x − 1)(√x + 1), so the limit is 1/(5 · 2) = 1/10.

The second factor above is 3x − p. ``check`` averages the quotient close to 1 on both sides."""
import math
from fractions import Fraction

PARAMS = {'p': 2}
ANSWER = Fraction(1, 10)
TOL = 1e-6
VARIANTS = [{'p': 1}, {'p': 0}, {'p': 5}]


def solve(p):
    return Fraction(3 - p, 10)


def check(p):
    g = lambda x: (math.sqrt(x) - 1) * (3 * x - p) / (3 * x * x - x - 2)
    h = 1e-4
    return (g(1 + h) + g(1 - h)) / 2
