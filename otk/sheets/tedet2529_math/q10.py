"""ข้อ 10 — The side of 6 cm is opposite 30°, 50° or 100°.

``check`` compares the sides by the sine rule; b is the 50°."""
from math import radians, sin

PARAMS = {'b': 50}
ANSWER = 3
VARIANTS = [{'b': 30}]


def solve(b=50):
    return len({30, b, 180 - 30 - b})


def check(b=50):
    angles = (30, b, 180 - 30 - b)
    seen = set()
    for k in angles:
        size = 6 / sin(radians(k))
        seen.add(tuple(sorted(round(size * sin(radians(t)), 6) for t in angles)))
    return len(seen)

