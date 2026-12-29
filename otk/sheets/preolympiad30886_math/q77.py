"""ข้อ 77 — The side is 4, so the circumference is 4π.

``check`` adds up a polygon with many sides round the circle."""
import math

PARAMS = {'area': 16}
ANSWER = 4 * math.pi
VARIANTS = [{'area': 36}, {'area': 64}, {'area': 2}]


def solve(area=16):
    return math.pi * math.sqrt(area)


def check(area=16):
    n, r = 200_000, math.sqrt(area) / 2
    return n * 2 * r * math.sin(math.pi / n)
