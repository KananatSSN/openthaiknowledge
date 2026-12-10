"""ข้อ 3 — cos⁴θ − sin⁴θ = (cos²θ − sin²θ)(cos²θ + sin²θ) = cos 2θ = cos(5π/6) = −√3/2.

The answer is cos⁴θ − sin⁴θ for θ = kπ/m. ``check`` raises to the fourth power directly."""

import math

PARAMS = {'k': 5, 'm': 12}
ANSWER = -math.sqrt(3) / 2
VARIANTS = [{'k': 1}, {'k': 1, 'm': 8}, {'k': 7, 'm': 12}]


def solve(k=5, m=12):
    return math.cos(2 * k * math.pi / m)


def check(k=5, m=12):
    t = k * math.pi / m
    return math.cos(t) ** 4 - math.sin(t) ** 4
