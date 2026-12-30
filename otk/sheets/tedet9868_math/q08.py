"""ข้อ 8 — A square of side 24.

``check`` lays the tiles; w is the width."""
from math import lcm

PARAMS = {'w': 8}
ANSWER = 6
VARIANTS = [{'w': 9}]


def solve(w=8):
    side = lcm(w, 12)
    return side // w * (side // 12)


def check(w=8):
    side = next(s for s in range(12, 999) if s % 12 == 0 and s % w == 0)
    return side * side / (12 * w)

