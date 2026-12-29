"""ข้อ 74 — r = (3 + 6 − √45)/2 = (9 − 3√5)/2.

``check`` divides the area by half the perimeter."""
import math

PARAMS = {'a': 3, 'b': 6}
ANSWER = (9 - 3 * math.sqrt(5)) / 2
VARIANTS = [{'b': 4}, {'a': 5, 'b': 12}, {'a': 2, 'b': 7}]


def solve(a=3, b=6):
    return (a + b - math.hypot(a, b)) / 2


def check(a=3, b=6):
    return a * b / (a + b + math.hypot(a, b))
