"""ข้อ 15 — the tank holds 3.14 × 9 × 2 = 56.52 m³ and the pool 6 × 8 × 2 = 96 m³: 58.875%, printed as 58.88 (option 1).

The answer is the percentage. ``check`` works in litres."""

from fractions import Fraction

PARAMS = {'r': 3, 'h': 2, 'w': 6, 'k': (4, 3), 'd': 2}
ANSWER = 58.875
VARIANTS = [{'h': 1}, {'r': 2}, {'w': 3, 'd': 1}]
TOL = 1e-9


def solve(r=3, h=2, w=6, k=(4, 3), d=2):
    return float(Fraction(314, 100) * r * r * h * 100 / (w * w * Fraction(*k) * d))


def check(r=3, h=2, w=6, k=(4, 3), d=2):
    tank = 3.14 * r * r * h * 1000
    pool = w * (w * k[0] / k[1]) * d * 1000
    return round(100 * tank / pool, 9)
