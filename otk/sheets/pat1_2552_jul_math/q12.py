"""ข้อ 12 — AB² + AC² = 2(AD² + BD²): 25 = 2(25/4 + BD²), BD = 5/2 and BC = 5.

``AB``, ``AC`` and ``AD`` are the lengths. ``check`` opens the angle A until the median fits."""
import math
from fractions import Fraction

PARAMS = {'AB': 4, 'AC': 3, 'AD': Fraction(5, 2)}
ANSWER = 5
VARIANTS = [{'AD': 2}, {'AB': 5, 'AC': 5, 'AD': 4}, {'AD': 3}]


def solve(AB, AC, AD):
    return math.sqrt(2 * (AB * AB + AC * AC) - 4 * AD * AD)


def check(AB, AC, AD):
    lo, hi = 0.0, math.pi
    for _ in range(200):
        t = (lo + hi) / 2
        C = (AC * math.cos(t), AC * math.sin(t))
        lo, hi = (t, hi) if math.hypot((AB + C[0]) / 2, C[1] / 2) > AD else (lo, t)
    return math.dist((AB, 0), C)
