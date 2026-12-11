"""ข้อ 6 — θ = arcsin(−3/5) has tan θ = −3/4, so tan(π/4 + θ) = (1 − 3/4)/(1 + 3/4) = 1/7.

The answer is tan(π/4 + arcsin(p/q)). ``check`` uses ``math`` directly."""

import math
from fractions import Fraction

PARAMS = {'p': -3, 'q': 5}
ANSWER = Fraction(1, 7)
VARIANTS = [{'p': 3}, {'p': 5, 'q': 13}, {'p': -8, 'q': 17}]


def solve(p=-3, q=5):
    a = math.isqrt(q * q - p * p)
    t = Fraction(p, a)
    return (1 + t) / (1 - t)


def check(p=-3, q=5):
    return math.tan(math.pi / 4 + math.asin(p / q))
