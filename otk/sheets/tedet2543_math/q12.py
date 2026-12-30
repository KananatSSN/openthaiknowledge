"""ข้อ 12 — 12 · 9 + 2.

``check`` tries the numbers; r is the 2 left."""
from math import lcm

PARAMS = {'r': 2}
ANSWER = 110
VARIANTS = [{'r': 1}]


def solve(r=2):
    m = lcm(3, 4, 6)
    return m * ((100 - r) // m + 1) + r


def check(r=2):
    out = [n for n in range(101, 120) if n % 3 == n % 4 == n % 6 == r]
    return out[0] if len(out) == 1 else None

