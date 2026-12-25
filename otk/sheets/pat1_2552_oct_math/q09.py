"""ข้อ 9 — the centres (0, 0) and (5, 5) are 5√2 apart and both radii are 1: 5√2 + 2.

49 is ``c``. ``check`` compares points of both circles, one for each degree."""
import math

PARAMS = {'c': 49}
ANSWER = 2 + 5 * math.sqrt(2)
VARIANTS = [{'c': 46}, {'c': 34}, {'c': 25}]


def solve(c):
    return 5 * math.sqrt(2) + 1 + math.sqrt(50 - c)


def check(c):
    r = math.sqrt(50 - c)
    ring = [(math.cos(math.radians(d)), math.sin(math.radians(d))) for d in range(360)]
    return max(math.dist(p, (5 + r * x, 5 + r * y)) for p in ring for x, y in ring)
