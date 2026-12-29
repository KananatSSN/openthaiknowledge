"""ข้อ 9 — 2 cos² 2x = 1 + sin 2x gives sin 2x = 1/2 (−1 makes the logarithm's argument 0). The base needs cos 2x > 0, so 2x = 30° or 390°: 15 + 195 = 210. The key has 15, but 195° lies in the interval too.

``check`` tries every half degree."""
from math import cos, log, radians, sin, sqrt

PARAMS = {'top': 360}
ANSWER = 210
VARIANTS = [{'top': 180}]


def solve(top=360):
    return sum(x for turn in range(0, 2 * top + 1, 360) for x in [(30 + turn) / 2] if x <= top)


def check(top=360):
    total = 0
    for h in range(2 * top + 1):
        t = radians(h)                          # 2x for x = h/2 degrees
        base, arg = sqrt(2) * cos(t), 1 + sin(t)
        if base > 1e-9 and abs(base - 1) > 1e-9 and arg > 1e-9 and abs(log(arg) / log(base) - 2) < 1e-9:
            total += h / 2
    return total
