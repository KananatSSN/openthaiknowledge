"""ข้อ 18 — 1 + 18 + 324 = 343 = 7³ is the first cube, so mn = 126.

``c`` is the 1. ``solve`` runs through m, ``check`` through n."""
import math

PARAMS = {'c': 1}
ANSWER = 126
VARIANTS = [{'c': 2}, {'c': 6}, {'c': 15}]


def solve(c):
    m = 1
    while True:
        v = m * m + m + c
        n = round(v ** (1 / 3))
        if n ** 3 == v:
            return m * n
        m += 1


def check(c):
    for n in range(1, 10000):
        d = 4 * (n ** 3 - c) + 1                          # the discriminant for m
        if d > 1 and math.isqrt(d) ** 2 == d:
            return (math.isqrt(d) - 1) // 2 * n
    return None
