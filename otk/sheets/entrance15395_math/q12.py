"""ข้อ 12 — 4(x − 1)² + (y + 2)² = 16 gives k₁ = 4; (y − 5)² − (x − 2)²/3 = 1 gives k₂ = 1.

``check`` cuts each curve with its axis."""
from math import sqrt

PARAMS = {'c': 8}                               # the ellipse ends in − c
ANSWER = '3'
VARIANTS = [{'c': -4}]
_R = (1, 2, 4, sqrt(3) / 2)


def solve(c=8):
    r = sqrt(c + 8)
    return ', '.join(str(i) for i, q in enumerate(_R, 1) if abs(r - q) < 1e-12)


def check(c=8):
    k1 = sqrt(16 - 4 * (4 - 8 - c)) / 2         # x = 1: y² + 4y − 4 − c = 0
    k2 = sqrt(900 - 12 * (-4 + 8 + 68)) / 6     # x = 2: 3y² − 30y + 72 = 0
    return ', '.join(str(i) for i, q in enumerate(_R, 1) if abs(k1 - q * k2) < 1e-9)
