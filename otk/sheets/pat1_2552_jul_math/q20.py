"""ข้อ 20 — 1/15 = 1/30 + 1/50 + 1/log_c d, so log_c d = 75.

``logs`` are the 30, 50 and 15. ``check`` takes d = e and finds c."""
import math
from fractions import Fraction

PARAMS = {'logs': (30, 50, 15)}
ANSWER = 75
VARIANTS = [{'logs': (30, 50, 10)}, {'logs': (4, 6, 2)}, {'logs': (12, 12, 5)}]


def solve(logs):
    a, b, abc = logs
    return 1 / (Fraction(1, abc) - Fraction(1, a) - Fraction(1, b))


def check(logs):
    a, b, abc = (math.exp(1 / v) for v in logs)
    return 1 / math.log(abc / (a * b))
