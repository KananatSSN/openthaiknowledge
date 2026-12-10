"""ข้อ 6 — x + y = 18 gives x² + y² ≥ 162 (x = y = 9); with u = y², xy² = (6 − u)u ≤ 9: a − b = 153.

The answer is a − b. ``check`` scans both constraints numerically."""

from fractions import Fraction

PARAMS = {'s': 18, 't': 6}
ANSWER = 153
VARIANTS = [{'s': 10}, {'t': 8}, {'s': 4, 't': 2}]
TOL = 1e-4


def solve(s=18, t=6):
    v = Fraction(s * s, 2) - Fraction(t * t, 4)
    return int(v) if v.denominator == 1 else float(v)


def check(s=18, t=6):
    a = min((x / 1000) ** 2 + (s - x / 1000) ** 2 for x in range(-1000 * s, 2000 * s))
    b = max((t - u / 1000) * (u / 1000) for u in range(0, 1000 * t + 1))
    v = a - b
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
