"""ข้อ 73 — (4/3)πr³ = 3·4πr² gives r = 9.

The volume is k times the surface. ``check`` tries whole radii."""
import math

PARAMS = {'k': 3}
ANSWER = 9
VARIANTS = [{'k': 2}, {'k': 5}, {'k': 1}]


def solve(k=3):
    return 3 * k


def check(k=3):
    return next(r for r in range(1, 100) if math.isclose(4 / 3 * math.pi * r ** 3, k * 4 * math.pi * r ** 2))
