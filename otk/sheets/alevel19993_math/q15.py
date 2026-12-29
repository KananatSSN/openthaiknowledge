"""ข้อ 15 — Sides a − d, a, a + d with a right angle give a = 4d, so the triangle is 3d, 4d, 5d with perimeter 12d.

``options`` are the printed divisors. ``check`` searches for the triangles."""
from math import gcd

PARAMS = {'options': (8, 9, 10, 12, 16)}
ANSWER = 12
VARIANTS = [{'options': (5, 6, 7, 8, 9)}, {'options': (4, 5, 10)}, {'options': (3, 7, 24)}]


def solve(options=(8, 9, 10, 12, 16)):
    one, = [n for n in options if 12 % n == 0]
    return one


def check(options=(8, 9, 10, 12, 16)):
    g = 0
    for b in range(2, 200):
        for d in range(1, b):
            if (b - d) ** 2 + b ** 2 == (b + d) ** 2:
                g = gcd(g, 3 * b)
    one, = [n for n in options if g % n == 0]
    return one
