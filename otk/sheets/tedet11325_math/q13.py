"""ข้อ 13 — x + y = 180 + 40 + z.

``check`` takes several figures; a is the 40°."""
from cmath import phase, rect
from math import degrees, radians

PARAMS = {'a': 40}
ANSWER = 220
VARIANTS = [{'a': 55}]


def solve(a=40):
    return 180 + a


def check(a=40):
    out = set()
    for z in (10, 25, 60):
        up, down, last = rect(1, radians(a)), rect(1, radians(270)), rect(1, radians(-z))
        x = degrees(abs(phase(up / down)))
        y = degrees(abs(phase(-down / last)))
        out.add(round(x + y - z, 6))
    return out.pop() if len(out) == 1 else None

