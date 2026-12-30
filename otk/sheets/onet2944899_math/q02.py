"""ข้อ 2 — A = 16³ = 4096 = 64².

``check`` counts up to the root; r is the 16."""
from math import isqrt

PARAMS = {'r': 16}
ANSWER = 64
VARIANTS = [{'r': 9}]


def solve(r=16):
    return isqrt(r ** 3)


def check(r=16):
    k = 1
    while k * k < r * r * r:
        k += 1
    return k

