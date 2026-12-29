"""ข้อ 7 — sin 21° = cos(90° − 21°) = cos 69°: option 1.

The answer lists the true options by number. ``check`` uses the sides of a right triangle with hypotenuse 1."""
import math

PARAMS = {'angle': 21, 'other': 69}
ANSWER = '1'
VARIANTS = [{'angle': 45, 'other': 45}, {'angle': 30, 'other': 50}]


def solve(angle=21, other=69):
    options = (angle + other == 90, angle == 45, False, False)      # cos = tan and tan 21 = cos 69 fail for these angles
    return ', '.join(str(i) for i, t in enumerate(options, 1) if t) or 'ไม่มี'


def check(angle=21, other=69):
    a, b = (math.sin(math.radians(angle)), math.cos(math.radians(angle)))
    c = math.sin(math.radians(90 - other))
    pairs = ((a, c), (a, b), (b, a / b), (a / b, c))
    return ', '.join(str(i) for i, (u, v) in enumerate(pairs, 1) if abs(u - v) < 1e-9) or 'ไม่มี'
