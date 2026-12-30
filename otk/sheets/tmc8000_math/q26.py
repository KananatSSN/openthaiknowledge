"""ข้อ 26 — The roots are √5 + √3 + √2 and √5 + √3 + 1, so the square is (√2 + 1)² = 3 + √8: 3 + 8 = 11.

``check`` computes the value and searches p and q; m is the 1 above the line."""
from math import sqrt

PARAMS = {'m': 1}
ANSWER = 11
VARIANTS = [{'m': 2}]


def solve(m=1):
    # m²(3 + √8) = 3m² + √(8m⁴)
    return 3 * m * m + 8 * m ** 4


def check(m=1):
    v = (m / (sqrt(10 + sqrt(60) + sqrt(40) + sqrt(24)) - sqrt(9 + sqrt(60) + sqrt(20) + sqrt(12)))) ** 2
    found = [p + round((v - p) ** 2) for p in range(1, int(v) + 1) if abs((v - p) ** 2 - round((v - p) ** 2)) < 1e-7 and round((v - p) ** 2) > 0]
    return min(found)
