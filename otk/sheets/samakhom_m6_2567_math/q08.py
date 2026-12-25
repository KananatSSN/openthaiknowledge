"""ข้อ 8 — 36 + 36 + 12u·v = 36 gives u·v = −3, so |u × v|² = 36 − 9 = 27.

``u``, ``v`` and ``w`` are the lengths 2, 3 and 6. ``check`` turns v until the length of 3u + 2v fits."""
import math
from fractions import Fraction

PARAMS = {'u': 2, 'v': 3, 'w': 6}
ANSWER = 27
VARIANTS = [{'w': 8}, {'u': 1, 'v': 2, 'w': 5}, {'u': 4, 'v': 5, 'w': 9}]


def solve(u, v, w):
    dot = Fraction(w * w - 9 * u * u - 4 * v * v, 12)
    return u * u * v * v - dot * dot


def check(u, v, w):
    lo, hi = 0.0, math.pi
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.hypot(3 * u + 2 * v * math.cos(t), 2 * v * math.sin(t)) > w else (lo, t)
    return (u * v * math.sin(lo)) ** 2
