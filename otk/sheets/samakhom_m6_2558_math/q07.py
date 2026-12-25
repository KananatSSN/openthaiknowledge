"""ข้อ 7 — tan(4 arctan(1/5)) = 120/119, and taking away 45° leaves 1/239: x = 239.

``n`` is the 5. ``solve`` doubles the tangent in fractions; ``check`` uses the inverse tangent."""
import math
from fractions import Fraction

PARAMS = {'n': 5}
ANSWER = 239
VARIANTS = [{'n': 4}, {'n': 6}, {'n': 3}]


def solve(n):
    t = Fraction(1, n)
    for _ in range(2):
        t = 2 * t / (1 - t * t)
    return (1 + t) / (t - 1)


def check(n):
    return 1 / math.tan(4 * math.atan(1 / n) - math.pi / 4)
