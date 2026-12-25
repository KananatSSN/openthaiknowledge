"""ข้อ 4 — a = (½ sin 45°)² = 1/8 and b = cos 45° = √2/2, so b² − 4a = 0: choice 1.

π/8 is given in degrees, and 3π/8 is its complement. The answer lists the true choices. ``check`` evaluates as printed."""
import math

PARAMS = {'deg': 22.5}
ANSWER = (1,)
VARIANTS = [{'deg': 0}, {'deg': 15}, {'deg': 30}]


def solve(deg):
    b2 = math.cos(math.radians(2 * deg)) ** 2            # b = cos 2θ and 4a = sin² 2θ = 1 − b²
    a = (1 - b2) / 4
    gaps = (b2 - 4 * a, 4 * b2 - 8 * a - 3, 16 * a * a - 8 * b2 - 1, 4 * a * a + b2 - 1, 4 * a * a + 4 * b2 - 1)
    return tuple(i for i, g in enumerate(gaps, 1) if abs(g) < 1e-9)


def check(deg):
    s, c = math.sin(math.radians(deg)) ** 2, math.sin(math.radians(90 - deg)) ** 2
    a, b = s * c, c - s
    pairs = ((b ** 2 - 4 * a, 0), (4 * b ** 2 - 8 * a, 3), (16 * a ** 2 - 8 * b ** 2, 1), (4 * a ** 2 + b ** 2, 1),
             (4 * a ** 2 + 4 * b ** 2, 1))
    return tuple(i for i, (x, y) in enumerate(pairs, 1) if abs(x - y) < 1e-9)
