"""ข้อ 4 — −1 + √40/√40 + ∛64 = −1 + 1 + 4 = 4.

``check`` works with logarithms."""
import math

PARAMS = {'inside': 1600, 'under': 40, 'cube': 256, 'four': 4}
ANSWER = 4
VARIANTS = [{'cube': 108}, {'inside': 6400, 'under': 20}, {'cube': 500}]


def solve(inside=1600, under=40, cube=256, four=4):
    return -1 + inside ** 0.25 / under ** 0.5 + (cube / four) ** (1 / 3)


def check(inside=1600, under=40, cube=256, four=4):
    second = math.exp(math.log(inside) / 4 - math.log(under) / 2)
    return -1 + second + math.exp((math.log(cube) - math.log(four)) / 3)
