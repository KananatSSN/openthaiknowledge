"""ข้อ 7 — The root must be a multiple of the prime 101: 101², 202² and 303² are below 10⁵.

``check`` tests all squares; e is the exponent of 10."""
from math import isqrt

PARAMS = {'e': 5}
ANSWER = 3
VARIANTS = [{'e': 6}]


def solve(e=5):
    return isqrt(10 ** e - 1) // 101


def check(e=5):
    return sum(k * k % 101 == 0 for k in range(1, 10 ** e) if k * k < 10 ** e)

