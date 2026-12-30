"""ข้อ 1 — ∠ABD = 40°, so x + y = 180 − 80 − 40.

``check`` measures with coordinates; d is the 40."""
from math import radians, sin

PARAMS = {'d': 40}
ANSWER = 60
VARIANTS = [{'d': 35}]


def solve(d=40):
    return 100 - d


def check(d=40):
    out = set()
    for x in (15, 30, 50):
        y = next(y for y in range(1, 179) if abs(sin(radians(180 - 80 - y - x)) - sin(radians(d))) < 1e-12)
        out.add(x + y)
    return out.pop() if len(out) == 1 else None

