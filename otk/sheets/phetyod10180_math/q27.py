"""ข้อ 27 — (1 − 15x + 90x²)(16 + 32x + 24x²) gives 24 − 480 + 1440 = 984.

The printed key gives 24, the first product alone. ``check`` multiplies the factors one by one."""
from math import comb

PARAMS = {'k': 3}
ANSWER = 984
VARIANTS = [{'k': 2}]


def solve(k=3):
    return sum(comb(5, i) * (-k) ** i * comb(4, 2 - i) * 2 ** (2 + i) for i in range(3))


def check(k=3):
    poly = [1]
    for a, b in [(1, -k)] * 5 + [(2, 1)] * 4:
        poly = [a * u + b * v for u, v in zip(poly + [0], [0] + poly)]
    return poly[2]
