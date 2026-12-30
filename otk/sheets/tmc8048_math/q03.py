"""ข้อ 3 — π < x < 50.1, so x = 4, …, 50: 47 numbers.

``check`` tests the inequality; top is the 50.1."""
from math import pi

PARAMS = {'top': 50.1}
ANSWER = 47
VARIANTS = [{'top': 30.5}]


def solve(top=50.1):
    return int(top) - 3


def check(top=50.1):
    return sum(1 / top < 1 / x < 1 / pi for x in range(-200, 201) if x)
