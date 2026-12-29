"""ข้อ 14 — The series is 1/3 − 1/27 + 1/243 − …, geometric with ratio −1/9: (1/3)/(10/9) = 3/10.

``check`` adds 200 terms."""
import math
from fractions import Fraction

PARAMS = {'b': 3}
ANSWER = Fraction(3, 10)
VARIANTS = [{'b': 2}, {'b': 4}, {'b': 5}]


def solve(b=3):
    return Fraction(1, b) / (1 + Fraction(1, b * b))


def check(b=3):
    return sum(b ** -n * math.sin(n * math.pi / 2) for n in range(1, 201))
