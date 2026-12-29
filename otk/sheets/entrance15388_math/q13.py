"""ข้อ 13 — sin 2α sin 2β = cos²(α − β) − cos²(α + β) = 48√3/100.

``check`` finds the angles."""
from math import acos, sin, sqrt

PARAMS = {'k': 4}                               # (3 ∓ k√3)/10
ANSWER = 0.8313843876330611
VARIANTS = [{'k': -4}, {'k': 2}]


def solve(k=4):
    return 12 * k * sqrt(3) / 100


def check(k=4):
    s, d = acos((3 - k * sqrt(3)) / 10), acos((3 + k * sqrt(3)) / 10)
    return sin(s + d) * sin(s - d)
