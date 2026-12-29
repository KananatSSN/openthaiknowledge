"""ข้อ 11 — 64·125/140 = 400/7 = 4 × 10² × 7⁻¹, so a = 4.

(2⁻ᵖ)⁻²/(140 × 5⁻³) = a × 10² × 7⁻¹. ``check`` tries whole a."""
from fractions import Fraction

PARAMS = {'p': 3}
ANSWER = 4
VARIANTS = [{'p': 2}, {'p': 4}, {'p': 5}]


def solve(p=3):
    return Fraction(4 ** p * 125 * 7, 140 * 100)


def check(p=3):
    left = (Fraction(2) ** -p) ** -2 / (140 * Fraction(5) ** -3)
    return next(a for a in range(1, 5000) if a * 100 * Fraction(1, 7) == left)
