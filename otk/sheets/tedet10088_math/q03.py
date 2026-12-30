"""ข้อ 3 — (x − 2y)² = (−11)².

``check`` computes with decimals; s is the 5."""
from math import sqrt

PARAMS = {'s': 5}
ANSWER = 121
VARIANTS = [{'s': 3}]


def solve(s=5):
    return (s + 6) ** 2


def check(s=5):
    x, y = 2 * sqrt(3) - s, sqrt(3) + 3
    return round(x * x - 4 * x * y + 4 * y * y, 9)

