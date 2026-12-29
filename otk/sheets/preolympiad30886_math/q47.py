"""ข้อ 47 — a/b + b/a = 5, so the sum of squares is 25 − 2 = 23.

a² + b² = kab. ``check`` solves for a/b."""
import math

PARAMS = {'k': 5}
ANSWER = 23
VARIANTS = [{'k': 3}, {'k': 4}, {'k': 7}]


def solve(k=5):
    return k * k - 2


def check(k=5):
    t = (k + math.sqrt(k * k - 4)) / 2
    return t * t + 1 / (t * t)
