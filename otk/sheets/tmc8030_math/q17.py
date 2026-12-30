"""ข้อ 17 — ∠ADB = 75° = ∠A, so AB = 1, BC = (√3 + 1)/2 and the area is (√3 + 3)/8.

``check`` uses coordinates; bd is BD."""
from math import cos, hypot, radians, sin, sqrt

PARAMS = {'bd': 1}
ANSWER = (3 ** 0.5 + 3) / 8
VARIANTS = [{'bd': 2}]


def solve(bd=1):
    return bd * bd * (sqrt(3) + 3) / 8


def check(bd=1):
    # B = (0, 0), C = (1, 0); A on the 60° ray and on the line from C with 45°
    x = 1 / (1 + sqrt(3))
    a = (x, sqrt(3) * x)
    u = 1 / (1 + 1 / sqrt(3))
    d = hypot(u, u / sqrt(3))
    assert abs(d * cos(radians(30)) - u) < 1e-12 and abs(sin(radians(60)) * 2 * x - a[1]) < 1e-12
    return a[1] / 2 * (bd / d) ** 2
