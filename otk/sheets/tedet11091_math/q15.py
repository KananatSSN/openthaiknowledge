"""ข้อ 15 — 36 + 4 · 4.

``check`` walks around the paper; s is the area cut away."""
from math import isqrt

PARAMS = {'s': 16}
ANSWER = 52
VARIANTS = [{'s': 36}]


def solve(s=16):
    small = isqrt(s // 4)
    return 4 * 9 + 4 * 2 * small


def check(s=16):
    a = next(k for k in range(1, 9) if 4 * k * k == s)
    part = (9 - a) / 2
    return 4 * sum((part, a, a, a, part))

