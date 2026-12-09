"""ข้อ 39 — three times the circumference means three times the radius and 9 times the area: 900%.

The answer is the percentage. ``check`` measures both circles with the same π."""

PARAMS = {'k': 3}
ANSWER = 900.0
VARIANTS = [{'k': 2}, {'k': 10}, {'k': 1}]
TOL = 1e-9


def solve(k=3):
    return 100.0 * k * k


def check(k=3):
    import math
    r = 1.7
    R = 2 * math.pi * r * k / (2 * math.pi)
    return math.pi * R * R / (math.pi * r * r) * 100
