"""ข้อ 28 — GFHE is as large as a square on EF, so EF = 8; the rest is two strips of 24 = 8 · 3.

``check`` tries the half length; s is the area of the whole figure."""
from math import isqrt

PARAMS = {'s': 112}
ANSWER = 22
VARIANTS = [{'s': 128}]


def solve(s=112):
    h = isqrt(64)
    rest = (s - 64) // 2 // h
    return 2 * (h + rest)


def check(s=112):
    h = next(h for h in range(1, 64) if 2 * (h * h) == 2 * 64)      # two folded corners, each half a square
    return next(2 * w for w in range(h, 200) if 2 * w * h - 2 * h * h // 2 == s)

