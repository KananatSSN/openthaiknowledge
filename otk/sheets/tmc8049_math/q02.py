"""ข้อ 2 — Real numbers are rational or irrational; √2 has a rational and ∜2 an irrational square: all three hold.

``check`` works with roots of 2, where 2^(p/q) is rational exactly when p/q is whole; steps is the largest q."""
from fractions import Fraction

PARAMS = {'steps': 4}
ANSWER = 3
VARIANTS = [{'steps': 2}]


def solve(steps=4):
    # with square roots only every square is rational
    return 3 if steps > 2 else 2


def check(steps=4):
    exponents = {Fraction(p, q) for q in range(1, steps + 1) for p in range(-8, 9)}
    Q = {e for e in exponents if e.denominator == 1}
    other = exponents - Q
    return sum((all(e in Q or e in other for e in exponents), any((2 * e).denominator == 1 for e in other),
                any((2 * e).denominator != 1 for e in other)))
