"""ข้อ 24 — Tiles of 6 cm: (72 · 114 + 48 · 60)/36.

``check`` tries the tile sizes; w is the 48 cm."""
from fractions import Fraction
from math import gcd

PARAMS = {'w': 48}
ANSWER = 308
VARIANTS = [{'w': 36}]


def solve(w=48):
    g = gcd(72, 54, w, 114)
    return Fraction(72 * 114 + w * 60, g * g)


def check(w=48):
    t = max(t for t in range(1, w + 1) if all(x % t == 0 for x in (72, 54, w, 114, 72 + w, 114 - 54)))
    return sum(1 for x in range(0, w + 72, t) for y in range(0, 114, t) if x >= w or y < 114 - 54)

