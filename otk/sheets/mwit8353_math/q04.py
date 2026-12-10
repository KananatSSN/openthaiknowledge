"""ข้อ 4 — heading north, turn 15° anticlockwise (345°), then 150° clockwise (135°, south-east): to head south (180°) turn 45° clockwise
(option 3). The leg lengths do not matter.

The answer is the clockwise turn in degrees (negative for anticlockwise). ``solve`` adds bearings; ``check`` turns a direction vector by
rotations and measures the last turn.
"""

import math

PARAMS = {"turns": (-15, 150), "target": 180}
ANSWER = 45
VARIANTS = [{"turns": (-15, 120)}, {"turns": (30, 60), "target": 0}, {"turns": (-90,), "target": 0}]


def solve(turns=(-15, 150), target=180):
    h = sum(turns) % 360
    t = (target - h) % 360
    return t if t <= 180 else t - 360


def check(turns=(-15, 150), target=180):
    x, y = 0.0, 1.0                               # north
    for t in turns:
        a = -math.radians(t)                      # clockwise is a negative rotation
        x, y = x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a)
    tx, ty = math.sin(math.radians(target)), math.cos(math.radians(target))
    ang = math.degrees(math.atan2(x * ty - y * tx, x * tx + y * ty))
    return -round(ang)
