"""ข้อ 31 — 1 + sin 2θ = 3/2 gives θ = 15°, tan 45° = 1 and arccos 1 = 0.

3/2 is ``v``. ``check`` finds θ by bisection."""
import math
from fractions import Fraction

PARAMS = {'v': Fraction(3, 2)}
ANSWER = 0
TOL = 1e-6
VARIANTS = [{'v': 1}, {'v': Fraction(6, 5)}, {'v': Fraction(27, 20)}]


def solve(v):
    return math.acos(min(1, math.tan(1.5 * math.asin(v - 1))))


def check(v):
    lo, hi = 0.0, math.pi / 4
    for _ in range(200):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if (math.sin(t) + math.cos(t)) ** 2 < v else (lo, t)
    return math.acos(min(1, math.tan(3 * lo)))
