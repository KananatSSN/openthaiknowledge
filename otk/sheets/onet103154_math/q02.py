"""ข้อ 2 — √((−2)²) = 2 and (2√2 + 2√2)/(4√2) = 1, so the value is 3.

``inside`` is 8, ``coef`` the 2 before √2, ``under`` 32. ``check`` works with multiples of √2."""
import math

PARAMS = {'base': -2, 'inside': 8, 'coef': 2, 'under': 32}
ANSWER = 3
VARIANTS = [{'base': -5}, {'coef': 6}, {'inside': 18, 'coef': 1}]


def solve(base=-2, inside=8, coef=2, under=32):
    return math.sqrt(base ** 2) + (inside ** 0.5 + coef * math.sqrt(2)) / math.sqrt(under)


def check(base=-2, inside=8, coef=2, under=32):
    root = {2 * k * k: k for k in range(1, 20)}      # √(2k²) = k√2
    return abs(base) + (root[inside] + coef) / root[under]
