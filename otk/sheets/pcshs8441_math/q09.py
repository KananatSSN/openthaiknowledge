"""ข้อ 9 — the rectangle between the diameters is (7 + 6 + 7) × 14 = 280; removing two half discs (154) leaves 126.

The answer is the shaded area with π = 22/7. ``check`` measures the half discs as strip sums scaled to π = 22/7."""

from fractions import Fraction

PARAMS = {'d': 14, 'gap': 6}
ANSWER = 126
VARIANTS = [{'gap': 10}, {'d': 28}, {'d': 28, 'gap': 3}]


def solve(d=14, gap=6):
    r = Fraction(d, 2)
    v = (2 * r + gap) * d - Fraction(22, 7) * r * r
    return int(v) if v.denominator == 1 else float(v)


def check(d=14, gap=6):
    import math
    r = d / 2
    n = 100000
    half = sum(math.sqrt(max(0.0, r * r - (-r + (i + 0.5) * 2 * r / n) ** 2)) for i in range(n)) * 2 * r / n
    v = (2 * r + gap) * d - 2 * half * (22 / 7) / math.pi
    return int(round(v)) if abs(v - round(v)) < 1e-3 else v
