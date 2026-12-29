"""ข้อ 72 — The space diagonal is √(9 + 16 + 25) = √50 = 5√2.

``check`` uses the base diagonal first."""
import math

PARAMS = {'a': 3, 'b': 4, 'c': 5}
ANSWER = 5 * math.sqrt(2)
VARIANTS = [{'c': 12}, {'a': 1, 'b': 2, 'c': 2}, {'a': 6, 'b': 8, 'c': 7}]


def solve(a=3, b=4, c=5):
    return math.sqrt(a * a + b * b + c * c)


def check(a=3, b=4, c=5):
    return math.hypot(math.hypot(a, b), c)
