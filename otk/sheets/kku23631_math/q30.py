"""ข้อ 30 — 90° → 45° → 22.5°: two bisections.

The answer is the count. ``solve`` uses log₂(90/22.5); ``check`` halves until it reaches the angle."""

PARAMS = {'start': 90.0, 'target': 22.5}
ANSWER = 2
VARIANTS = [{'target': 11.25}, {'target': 45.0}, {'start': 60.0, 'target': 7.5}]


def solve(start=90.0, target=22.5):
    import math
    return round(math.log2(start / target))


def check(start=90.0, target=22.5):
    n, a = 0, start
    while a > target + 1e-12:
        a /= 2
        n += 1
    return n
