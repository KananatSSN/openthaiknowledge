"""ข้อ 31 — with m = sin²θ cos²θ the left side is 2/m − 2 = 7, so m = 2/9, sin² 2θ = 8/9 and tan² 2θ = 8.

7 is ``v``. ``check`` finds θ below 45° by bisection."""
import math
from fractions import Fraction

PARAMS = {'v': 7}
ANSWER = 8
VARIANTS = [{'v': 8}, {'v': 10}, {'v': 14}]


def solve(v):
    return Fraction(8, v - 6)


def check(v):
    def left(t):
        s, c = math.sin(t) ** 2, math.cos(t) ** 2
        return c / s + s / c + 1 / s + 1 / c
    lo, hi = 0.01, math.pi / 4
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if left(t) > v else (lo, t)
    return math.tan(2 * lo) ** 2
