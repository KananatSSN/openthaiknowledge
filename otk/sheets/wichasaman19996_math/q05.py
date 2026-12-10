"""ข้อ 5 — with C = 90° and A = 30°, the leg AC = BC/tan 30° = 6√3, so the area is ½ · 6 · 6√3 = 18√3.

The answer is the area from angle A and the side opposite it. ``check`` goes through the hypotenuse
c = a/sin A and the cosine."""

import math

PARAMS = {'A': 30, 'a': 6}
ANSWER = 18 * math.sqrt(3)
VARIANTS = [{'A': 45}, {'A': 60, 'a': 4}, {'a': 10}]


def solve(A=30, a=6):
    return a * a / (2 * math.tan(math.radians(A)))


def check(A=30, a=6):
    c = a / math.sin(math.radians(A))
    b = c * math.cos(math.radians(A))
    return a * b / 2
