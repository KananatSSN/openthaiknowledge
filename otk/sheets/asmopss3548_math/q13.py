"""ข้อ 13 — 2cos² 3θ + cos 3θ = 0: cos 3θ = 0 or −1/2, so 3θ = 90, 120, 240, 270, 450, 480 and the sum is 1650/3.

``check`` tries every whole degree."""
from math import cos, radians, sin

PARAMS = {'top': 180}
ANSWER = 550
VARIANTS = [{'top': 90}]


def solve(top=180):
    return sum(t + 360 * k for k in range(top // 120 + 1) for t in (90, 120, 240, 270) if t + 360 * k <= 3 * top) / 3


def check(top=180):
    return sum(d for d in range(top + 1) if abs(cos(radians(3 * d)) + 2 - 2 * sin(radians(3 * d)) ** 2) < 1e-9)
