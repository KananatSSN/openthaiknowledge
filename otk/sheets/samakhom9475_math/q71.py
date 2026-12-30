"""ข้อ 71 — 4.5 cos x runs through [−4.5, 4.5], so the floor takes the values −5, …, 4: ten.

``check`` samples the interval; k is the 4.5."""
from math import cos, floor, pi

PARAMS = {'k': 4.5}
ANSWER = 10
VARIANTS = [{'k': 2.5}]


def solve(k=4.5):
    return floor(k) - floor(-k) + 1


def check(k=4.5):
    n = 100000
    return len({floor(k * cos(-pi + 2 * pi * i / n)) for i in range(n + 1)})
