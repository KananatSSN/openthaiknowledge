"""ข้อ 25 — a ball of diameter 28 (its circle 22/7 × 14² = 616 cm²) is 40 cm² more than a square box: 576 = 24², perimeter 96 cm.

The answer is the perimeter (π = 22/7). ``check`` searches the side."""

from fractions import Fraction

PARAMS = {'d': 28, 'more': 40}
ANSWER = 96
VARIANTS = [{'more': 192}, {'d': 14, 'more': 54}, {'d': 56, 'more': 160}]
NOTE = 'Assumes π = 22/7, as the transcriber did.'


def solve(d=28, more=40):
    area = Fraction(22, 7) * Fraction(d, 2) ** 2 - more
    from math import isqrt
    s = isqrt(int(area))
    return 4 * s if s * s == area else None


def check(d=28, more=40):
    area = 22 * d * d / 28 - more
    s = next((s for s in range(1, 10 ** 4) if abs(s * s - area) < 1e-9), None)
    return 4 * s if s else None
