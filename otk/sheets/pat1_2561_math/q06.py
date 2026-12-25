"""ข้อ 6 — 2 sin 130° = 2 cos(60° − 20°) = cos 20° + √3 sin 20°, and cos 290° = sin 20°, so tan A = √3, A = 60°;
sin 90° cos 30° = √3/2.

t is the angle 20° (130° = 150° − t, 290° = 270° + t) and p the angle π/6 in degrees. ``check`` evaluates as printed."""
import math

PARAMS = {'t': 20, 'p': 30}
ANSWER = math.sqrt(3) / 2
VARIANTS = [{'t': 35}, {'t': 50, 'p': 15}, {'p': 45}]


def solve(t, p):
    return math.sin(math.radians(p + 60)) * math.cos(math.radians(p - 60))


def check(t, p):
    s, c = (lambda d: math.sin(math.radians(d))), (lambda d: math.cos(math.radians(d)))
    A = math.degrees(math.atan((2 * s(150 - t) - c(t)) / c(270 + t)))
    return s(p + A) * c(p - A)
