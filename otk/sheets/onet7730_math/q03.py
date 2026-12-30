"""ข้อ 3 — Each triangle has 1 m², so its legs are √2 and its base is 2: x = √2 + 2 + √2 = 4.83. The answer is the option number.

``check`` finds x from the whole area; s is the shaded area."""
from math import sqrt

PARAMS = {'s': 8}
ANSWER = 1
VARIANTS = [{'s': 11}]


def solve(s=8):
    leg = sqrt(s / 4)
    x = 2 * leg + leg * sqrt(2)
    return next((k for k, (a, b) in enumerate(((4.5, 5), (5, 5.5), (5.5, 6), (6, 6.5)), 1) if a <= x < b), None)


def check(s=8):
    low, high = 0, 100
    for _ in range(80):
        x = (low + high) / 2
        # the octagon is 2(√2 − 1)x², four corners of the square are left
        low, high = (x, high) if 2 * (x * x - 2 * (sqrt(2) - 1) * x * x) < s else (low, x)
    return int((low - 4.5) * 2) + 1 if 4.5 < low < 6.5 else None

