"""ข้อ 151 — 3a − 4b = 5√3 and 4a + 3b = 5 give a = (4 + 3√3)/5 and b = (3 − 4√3)/5: the sum is (7 − √3)/5.

``check`` turns u by 30° each way and measures the angle with v; w is |w|."""
from math import acos, cos, degrees, hypot, radians, sin, sqrt

PARAMS = {'w': 2}
ANSWER = (7 - 3 ** 0.5) / 5
VARIANTS = [{'w': 5}]


def solve(w=2):
    return w * (7 - sqrt(3)) / 10


def check(w=2):
    found = []
    for t in (radians(30), radians(-30)):
        x, y = 3 / 5, -4 / 5
        a, b = w * (x * cos(t) - y * sin(t)), w * (x * sin(t) + y * cos(t))
        if abs(degrees(acos((4 * a + 3 * b) / 5 / hypot(a, b))) - 60) < 1e-9:
            found.append(a + b)
    assert len(found) == 1
    return found[0]
