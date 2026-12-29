"""ข้อ 77 — The largest inscribed quadrilateral is a square of area 2r², so a + b = (π + 2)r².

The answer is for the sample r. ``check`` searches quadrilaterals with corners on a fine grid of arcs."""
import math

PARAMS = {'r': 1}
ANSWER = math.pi + 2
VARIANTS = [{'r': 2}, {'r': 3}, {'r': 0.5}]


def solve(r=1):
    return (math.pi + 2) * r * r


def check(r=1):
    best, step = 0.0, math.radians(10)
    for i in range(1, 34):
        for j in range(1, 35 - i):
            for k in range(1, 36 - i - j):
                arcs = (i, j, k, 36 - i - j - k)
                best = max(best, sum(math.sin(n * step) for n in arcs) / 2)
    return math.pi * r * r + best * r * r
