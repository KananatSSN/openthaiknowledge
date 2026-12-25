"""ข้อ 6 — sin(17π/7) = sin(3π/7), so the arccos is π/2 − 3π/7 = π/14; sin(10π/7) = sin(−3π/7), so the arcsin is −3π/7.
The difference is π/2.

The answer is the multiple of π. ``check`` evaluates in floating point."""
import math
from fractions import Fraction

PARAMS = {'p': 17, 'q': 10, 'n': 7}
ANSWER = Fraction(1, 2)
VARIANTS = [{'p': 9}, {'q': 5, 'n': 9}, {'p': 23, 'q': 31, 'n': 11}]


def solve(p, q, n):
    def principal(t):                                    # arcsin(sin tπ)/π
        t = (t + Fraction(1, 2)) % 2 - Fraction(1, 2)
        return t if t <= Fraction(1, 2) else 1 - t
    return Fraction(1, 2) - principal(Fraction(p, n)) - principal(Fraction(q, n))


def check(p, q, n):
    return (math.acos(math.sin(p * math.pi / n)) - math.asin(math.sin(q * math.pi / n))) / math.pi
