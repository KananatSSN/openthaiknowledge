"""ข้อ 19 — c⃗ = −(a⃗ + b⃗), so cos = −(a⃗·b⃗ + 1)/|a⃗ + b⃗| = −2/√7 and the angle is π − arcsin √(3/7).

The lengths are p, q and the angle between a⃗ and b⃗ is in degrees. ``check`` uses coordinates and directions."""
import math

PARAMS = {'p': 2, 'q': 1, 'angle': 60}
ANSWER = math.pi - math.asin(math.sqrt(3 / 7))
VARIANTS = [{'angle': 90}, {'p': 3, 'angle': 120}, {'p': 1, 'q': 4, 'angle': 45}]


def solve(p, q, angle):
    dot = p * q * math.cos(math.radians(angle))
    return math.acos(-(dot + q * q) / (q * math.sqrt(p * p + q * q + 2 * dot)))


def check(p, q, angle):
    t = math.radians(angle)
    c = (-(q + p * math.cos(t)), -p * math.sin(t))       # b⃗ lies along the x axis
    return abs(math.atan2(c[1], c[0]))
