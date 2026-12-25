"""ข้อ 33 — AB⃗ = (√3, 1) has length 2 and points 30° up, so AC⃗ points 30° down (90° up would leave quadrant 4) with length 4√3:
C = (9, −2√3) and 81 + 12 = 93.

|AC⃗| is ``ratio`` times |AB⃗|. ``check`` turns AC⃗ until the angle is 60°."""
import math

PARAMS = {'ratio': 2 * math.sqrt(3)}
ANSWER = 93
TOL = 1e-6
VARIANTS = [{'ratio': 1}, {'ratio': 2}, {'ratio': 5}]


def solve(ratio):
    a, b = 3 + ratio * math.sqrt(3), -ratio
    return a * a + b * b


def check(ratio):
    u = (math.sqrt(3), 1.0)
    size = ratio * math.hypot(*u)
    lo, hi = -math.pi / 2, 0.0                           # directions that go down to the right
    for _ in range(100):
        t = (lo + hi) / 2
        cos = (u[0] * math.cos(t) + u[1] * math.sin(t)) / math.hypot(*u)
        lo, hi = (t, hi) if cos < 0.5 else (lo, t)
    return (3 + size * math.cos(lo)) ** 2 + (size * math.sin(lo)) ** 2
