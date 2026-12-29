"""ข้อ 50 — V = πh²(12 − h)/3 is greatest at h = 8: 256π/3.

``check`` searches over the height."""
from math import pi

PARAMS = {'R': 6}
ANSWER = 268.082573106329
VARIANTS = [{'R': 3}]


def solve(R=6):
    return 32 * pi * R ** 3 / 81


def check(R=6):
    def volume(h):
        return pi / 3 * (R * R - (h - R) ** 2) * h
    lo, hi = 0.0, 2.0 * R
    for _ in range(200):
        u, v = lo + (hi - lo) / 3, hi - (hi - lo) / 3
        lo, hi = (u, hi) if volume(u) < volume(v) else (lo, v)
    return volume(lo)
