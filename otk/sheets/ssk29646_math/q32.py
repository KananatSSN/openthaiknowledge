"""ข้อ 1.32 — tan A = 12/5, so (sin A + cos A)/(sin A − cos A) = (12 + 5)/(12 − 5) = 17/7 = 2 3/7.

The answer is the value. ``check`` uses the angle itself."""

from fractions import Fraction

PARAMS = {'cot': (5, 12)}
ANSWER = 17 / 7
VARIANTS = [{'cot': (3, 4)}, {'cot': (8, 15)}, {'cot': (1, 2)}]
TOL = 1e-12


def solve(cot=(5, 12)):
    t = Fraction(cot[1], cot[0])
    return float((t + 1) / (t - 1))


def check(cot=(5, 12)):
    import math
    A = math.atan2(cot[1], cot[0])
    return (math.sin(A) + math.cos(A)) / (math.sin(A) - math.cos(A))
