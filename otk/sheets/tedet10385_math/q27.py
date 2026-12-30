"""ข้อ 27 — Each part equals a sector of 30°: 2 · 256π/12.

``check`` adds thin strips under the arc; d is the 32 cm."""
from fractions import Fraction
from math import cos, pi, sin, sqrt

PARAMS = {'d': 32}
ANSWER = 128
VARIANTS = [{'d': 24}]


def solve(d=32):
    return 3 * 2 * Fraction(d * d, 4) / 12


def check(d=32):
    r, n = d / 2, 20000
    area = 0.0
    for low, high in ((-cos(pi / 6), -cos(pi / 3)), (sin(pi / 6), sin(pi / 3))):
        w = (high - low) / n
        area += sum(sqrt(1 - (low + (k + 0.5) * w) ** 2) for k in range(n)) * w
    return round(3 * area * r * r / pi, 5)

