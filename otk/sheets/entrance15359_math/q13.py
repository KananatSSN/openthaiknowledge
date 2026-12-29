"""ข้อ 13 — the area under y = √(r² − x²) is half a circle: πr²/2 = 2π for r = 2.

``check`` adds the areas of thin strips after the substitution x = r sin t."""
from math import cos, pi

PARAMS = {'r': 2}
ANSWER = 6.283185307179586
VARIANTS = [{'r': 1}, {'r': 3}]


def solve(r=2):
    return pi * r * r / 2


def check(r=2):
    n = 2000
    h = pi / n
    return sum((r * cos(-pi / 2 + (i + 0.5) * h)) ** 2 * h for i in range(n))
