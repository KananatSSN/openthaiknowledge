"""ข้อ 12 — ∠ADB = ∠ACB = 16°, and the outer angle ∠APB of the triangle APD is 32° + 16° = 48°.

``check`` measures with coordinates; a is the 32."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'a': 32}
ANSWER = 48
TOL = 1e-09
VARIANTS = [{'a': 40}]


def solve(a=32):
    return a + 16


def check(a=32):
    d, c = 1 + 0j, rect(1, radians(2 * a))                    # arc DC, then C to B to A
    b = rect(1, radians(2 * a + 70))
    q = b * rect(1, radians(32))
    # directions of AC and BD
    u, v = c - q, d - b
    angle = degrees(abs(phase(-u / -v)))
    return min(angle, 180 - angle) if a + 16 < 90 else angle

