"""ข้อ 1.24 — 3.14 × (16² − 10²) = 3.14 × 156 = 489.84 cm².

The answer is the ring's area with π = 3.14. ``check`` subtracts the discs."""

from fractions import Fraction

PARAMS = {'R': 16, 'r': 10}
ANSWER = 489.84
VARIANTS = [{'R': 20}, {'r': 6}, {'R': 12, 'r': 5}]
TOL = 1e-9


def solve(R=16, r=10):
    return float(Fraction(314, 100) * (R * R - r * r))


def check(R=16, r=10):
    return round(3.14 * R * R - 3.14 * r * r, 9)
