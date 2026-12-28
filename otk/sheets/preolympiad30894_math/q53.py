"""ข้อ 53 — The side is 20; half-diagonals d/2 and d give 5d²/4 = 400, d = 40/√5, and 3d = 120/√5.

Diagonals 1 : k. ``check`` bisects on the shorter diagonal."""
import math

PARAMS = {'perimeter': 80, 'k': 2}
ANSWER = 120 / math.sqrt(5)
VARIANTS = [{'perimeter': 52}, {'k': 3}, {'perimeter': 100, 'k': 4 / 3}]


def solve(perimeter=80, k=2):
    return (1 + k) * perimeter / (2 * math.sqrt(1 + k * k))


def check(perimeter=80, k=2):
    lo, hi = 0.0, float(perimeter)
    for _ in range(200):
        d = (lo + hi) / 2
        lo, hi = (d, hi) if 4 * math.hypot(d / 2, k * d / 2) < perimeter else (lo, d)
    return d + k * d
