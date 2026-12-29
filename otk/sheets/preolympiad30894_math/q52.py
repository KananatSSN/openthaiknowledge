"""ข้อ 52 — 9² + 40² = 41² makes B right with area 180; tan A = 40/9, so A is about 77°, not 30°.

The answer lists the wrong statements. ``check`` measures from coordinates."""
import math

PARAMS = {'ab': 9, 'bc': 40, 'ac': 41}
ANSWER = 'ก'
VARIANTS = [{'ab': 40, 'bc': 9}, {'ac': 42}, {'ab': 15, 'bc': 24, 'ac': 30}]


def solve(ab=9, bc=40, ac=41):
    right_b = ab * ab + bc * bc == ac * ac
    sides = sorted((ab, bc, ac))
    s = sum(sides) / 2
    area = math.sqrt(s * (s - ab) * (s - bc) * (s - ac))
    cos_a = (ab * ab + ac * ac - bc * bc) / (2 * ab * ac)
    truth = {'ก': math.isclose(cos_a, math.cos(math.pi / 6)), 'ข': right_b, 'ค': math.isclose(area, 180),
             'ง': sides[0] ** 2 + sides[1] ** 2 == sides[2] ** 2}
    return ', '.join(k for k, t in truth.items() if not t)


def check(ab=9, bc=40, ac=41):
    x = (ab * ab + ac * ac - bc * bc) / (2 * ab)     # A at the origin, B = (ab, 0), C = (x, y)
    y = math.sqrt(ac * ac - x * x)
    a = math.degrees(math.atan2(y, x))
    b = math.degrees(math.atan2(y, ab - x))
    c = 180 - a - b
    truth = {'ก': abs(a - 30) < 1e-9, 'ข': abs(b - 90) < 1e-9, 'ค': abs(ab * y / 2 - 180) < 1e-9,
             'ง': any(abs(t - 90) < 1e-9 for t in (a, b, c))}
    return ', '.join(k for k, t in truth.items() if not t)
