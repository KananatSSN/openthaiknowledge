"""ข้อ 3 — tan(A + B) = (2 + 3)/(1 − 6) = −1 with A + B in (0, π), so A + B = 3π/4.

The answer is A + B. ``check`` adds the arctangents."""

import math

PARAMS = {'p': 2, 'q': 3}
ANSWER = 3 * math.pi / 4
VARIANTS = [{'p': 1, 'q': 1}, {'p': 1, 'q': 2}, {'p': 5, 'q': 7}]


def solve(p=2, q=3):
    t = (p + q) / (1 - p * q) if p * q != 1 else math.inf
    s = math.atan(t)
    return s + math.pi if s < 0 else (math.pi / 2 if t == math.inf else s)


def check(p=2, q=3):
    return math.atan(p) + math.atan(q)
