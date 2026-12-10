"""ข้อ 2 — the real fifth root of −1/32 is −1/2, and (−1/2)⁻³ = −8.

The answer is (num/den)^(p/q) for odd q. ``solve`` takes the exact root; ``check`` works in floats with the sign set apart."""

from fractions import Fraction

PARAMS = {'num': -1, 'den': 32, 'p': -3, 'q': 5}
ANSWER = -8
VARIANTS = [{'p': 3}, {'num': -243, 'den': 1, 'p': 2}, {'num': 8, 'den': 27, 'p': -2, 'q': 3}]


def solve(num=-1, den=32, p=-3, q=5):
    root = lambda v: next(s * r for r in range(abs(v) + 1) for s in (1, -1) if (s * r) ** q == v)
    return Fraction(root(num), root(den)) ** p


def check(num=-1, den=32, p=-3, q=5):
    base = num / den
    sign = -1 if base < 0 and p % 2 else 1          # odd q keeps the sign of the root
    return sign * abs(base) ** (p / q)
