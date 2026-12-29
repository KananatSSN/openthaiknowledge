"""ข้อ 10 — L₂ is x + y = 2, so a + b = 2 at once.

``check`` solves for the meeting point."""
from fractions import Fraction as F

PARAMS = {'p': (3, -1), 'm': -1}
ANSWER = 2
VARIANTS = [{'p': (4, 1)}, {'p': (0, 1), 'm': 1}]


def solve(p=(3, -1), m=-1):
    # y = 2x − 8 and y = m(x − p₁) + p₂
    x = F(p[1] - m * p[0] + 8, 2 - m)
    return x + 2 * x - 8


def check(p=(3, -1), m=-1):
    slope = F(2 + 6, 5 - 1)
    for k in range(-120, 121):
        x = F(k, 3)
        y = 2 + slope * (x - 5)
        if y == p[1] + m * (x - p[0]):
            return x + y
