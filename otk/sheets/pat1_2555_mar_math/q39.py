"""ข้อ 39 — 3a² = 3b² with a ≠ b gives b = −a; f′(1) = 3 + a = 9, a = 6, b = −6. ∫₀² = 4 + 12 − 12 = 4.

The 9 is ``k``. ``check`` tries whole numbers a and b."""
from fractions import Fraction

PARAMS = {'k': 9}
ANSWER = 4
VARIANTS = [{'k': 5}, {'k': 2}, {'k': -4}]


def solve(k):
    a = k - 3
    return 4 + 2 * a - 2 * a


def check(k):
    out = set()
    h = Fraction(1, 10 ** 6)
    for a in range(-20, 21):
        for b in range(-20, 21):
            f = lambda x: x ** 3 + a * x + b
            slope = lambda x: (f(x + h) - f(x - h)) / (2 * h) - h * h
            if a != b and slope(a) == slope(b) and slope(1) == k:
                out.add((f(0) + 4 * f(1) + f(2)) / Fraction(3))
    return out.pop() if len(out) == 1 else None
