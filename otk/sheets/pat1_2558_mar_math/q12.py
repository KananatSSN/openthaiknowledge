"""ข้อ 12 — three vectors with sum 0̅: |a̅|/sin 105° = |b̅|/sin 120° = |c̅|/sin 135°. So
|b̅| + |c̅| = 5(sin 120° + sin 135°)/sin 105° = (10 + 5√6)/(1 + √3).

``angles`` are those of (a̅, b̅), (b̅, c̅), (c̅, a̅) in degrees. ``check`` solves for the two lengths in coordinates."""
import math

PARAMS = {'size': 5, 'angles': (135, 105, 120)}
ANSWER = (10 + 5 * math.sqrt(6)) / (1 + math.sqrt(3))
VARIANTS = [{'angles': (120, 120, 120)}, {'angles': (150, 90, 120)}, {'size': 8, 'angles': (100, 140, 120)}]


def solve(size, angles):
    ab, bc, ca = (math.sin(math.radians(t)) for t in angles)
    return size * (ca + ab) / bc


def check(size, angles):
    t, u = math.radians(angles[0]), -math.radians(angles[2])
    assert sum(angles) == 360
    # size + b cos t + c cos u = 0 and b sin t + c sin u = 0
    det = math.cos(t) * math.sin(u) - math.cos(u) * math.sin(t)
    b, c = -size * math.sin(u) / det, size * math.sin(t) / det
    assert b > 0 and c > 0
    return b + c
