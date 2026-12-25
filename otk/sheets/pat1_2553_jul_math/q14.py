"""ข้อ 14 — 2x² + 5x = 3 gives x = ½. Changing bases, y = (log 4/log 2)(log 6/log 4)(log 8/log 6) = 3, so xʸ = ⅛.

27 is 3 to the power ``k``. ``check`` solves for x by bisection and evaluates y as printed."""
import math

PARAMS = {'k': 3}
ANSWER = 1 / 8
VARIANTS = [{'k': 7}, {'k': 12}, {'k': 1}]


def solve(k):
    return ((-5 + math.sqrt(25 + 8 * k)) / 4) ** 3


def check(k):
    lo, hi = 0.0, 20.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 5 * x + x * x * math.log(9, 3) < k else (lo, x)
    top = math.log(3, 2) * math.log(5, 4) * math.log(7, 6)
    return lo ** (top / (math.log(3, 4) * math.log(5, 6) * math.log(7, 8)))
