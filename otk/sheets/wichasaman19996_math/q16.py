"""ข้อ 16 — with C = 90°: sin A = cos B (ก); A = 2B makes A = 60° and cos A = 1/2 (ข); tan A = sin A/cos A
exceeds sin A since 0 < cos A < 1 (ค); a < b means A < B, and sin rises on (0°, 90°) (ง). All four hold.

The answer is how many of ก–ง hold when ข's condition reads A = kB. ``check`` samples right triangles."""

import math

PARAMS = {'k': 2}
ANSWER = 4
VARIANTS = [{'k': 3}, {'k': 0.5}, {'k': 5}]


def solve(k=2):
    A = 90 * k / (k + 1)
    return 3 + (abs(math.cos(math.radians(A)) - 0.5) < 1e-12)


def check(k=2):
    good = [True, True, True, True]
    for i in range(1, 179):
        A = math.radians(i / 2)
        B = math.pi / 2 - A
        a, b = math.sin(A), math.cos(A)                     # hypotenuse 1
        good[0] &= abs(math.sin(A) - math.cos(B)) < 1e-12
        good[2] &= math.sin(A) < math.tan(A)
        if b - a > 1e-9:                                    # a < b, clear of A = 45°
            good[3] &= math.sin(A) < math.sin(B)
    B = math.pi / 2 / (k + 1)
    good[1] = abs(math.cos(k * B) - 0.5) < 1e-12
    return sum(good)
