"""ข้อ 4 — B points to 60°, so A points to 0° or 120°; b ≠ 0 leaves 120° and a = −½.

``angle`` is the 60° between them. The answer lists the values of a in order. ``check`` solves a² + b² = 1 with the dot product."""
import math

PARAMS = {'angle': 60}
ANSWER = (-0.5,)
VARIANTS = [{'angle': 30}, {'angle': 120}, {'angle': 90}]


def solve(angle):
    return tuple(sorted(math.cos(math.radians(d)) for d in (60 - angle, 60 + angle) if d % 180))


def check(angle):
    c = math.cos(math.radians(angle))
    # b = (2c − a)/√3, so 4a² − 4ca + 4c² − 3 = 0
    d = math.sqrt(16 * c * c - 16 * (4 * c * c - 3))
    return tuple(a for a in ((4 * c - d) / 8, (4 * c + d) / 8) if abs(2 * c - a) > 1e-9)
