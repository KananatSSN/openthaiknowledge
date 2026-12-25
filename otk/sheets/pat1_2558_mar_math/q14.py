"""ข้อ 14 — sin(α + θ)cos(α − θ) = 5 sin(α − θ)cos(α + θ) becomes sin 2α + sin 2θ = 5(sin 2α − sin 2θ), so
sin 2θ/sin 2α = 4/6 = 2/3.

5 is ``k``. ``check`` takes α = 40° and finds θ by bisection."""
import math
from fractions import Fraction

PARAMS = {'k': 5}
ANSWER = Fraction(2, 3)
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 9}]


def solve(k):
    return Fraction(k - 1, k + 1)


def check(k):
    al = math.radians(40)
    lo, hi = 0.0, al
    for _ in range(100):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if math.tan(al + t) < k * math.tan(al - t) else (lo, t)
    return math.sin(2 * lo) / math.sin(2 * al)
