"""ข้อ 23 — ⁴√x = 3 gives A = {81}; B = {4, 12}; A + B = {85, 93}, whose sum is 178.

``check`` scans the integers for solutions."""
from math import sqrt

PARAMS = {'c': 6}
ANSWER = 178
VARIANTS = [{'c': 2}]


def solve(c=6):
    x = ((1 + sqrt(1 + 4 * c)) / 2) ** 4
    # (2x + 1) = 4 + 4√(x − 3) + x − 3 → s² − 4s + 3 = 0 with s = √(x − 3)
    return sum(x + s * s + 3 for s in (1, 3))


def check(c=6):
    A = [x for x in range(1000) if abs(sqrt(x) - sqrt(sqrt(x)) - c) < 1e-9]
    B = [x for x in range(3, 1000) if abs(sqrt(2 * x + 1) - sqrt(x - 3) - 2) < 1e-9]
    return sum({a + b for a in A for b in B})
