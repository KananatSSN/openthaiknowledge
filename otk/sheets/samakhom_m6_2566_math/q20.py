"""ข้อ 20 — cot θ − 3 cot 3θ = 4 sin 2θ/(1 + 2 cos 2θ), so f = 2 + 4 sin 2θ + 4 cos 2θ, at most 2 + 4√2.

``c`` is the 2 in the bracket. ``check`` samples f."""
import math

PARAMS = {'c': 2}
ANSWER = 2 + 4 * math.sqrt(2)
TOL = 1e-4
VARIANTS = [{'c': 1}, {'c': 3}, {'c': 0}]


def solve(c):
    return c + math.sqrt(16 + 4 * c * c)


def check(c):
    top = -100
    for k in range(20000):
        t = math.pi * (k + 0.37) / 20000
        top = max(top, (1 / math.tan(t) - 3 / math.tan(3 * t) + c) * (1 + 2 * math.cos(2 * t)))
    return top
