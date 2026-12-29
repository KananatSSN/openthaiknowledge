"""ข้อ 29 — f = x³/3 + x² − 3x + c has its maximum c + 9 at −3 and minimum c − 5/3 at 1; 9 + c = 3c − 5.

``check`` tries c in steps of 1/6 with f added up from the slope."""
from fractions import Fraction as F

PARAMS = {'times': 3}
ANSWER = 7
VARIANTS = [{'times': 2}, {'times': 5}]


def solve(times=3):
    return (9 + F(5, 3) * times) / (times - 1)


def check(times=3):
    def rise(b):                        # Simpson from 0 to b, exact for a quadratic slope
        return F(b, 6) * sum(w * (x * x + 2 * x - 3) for w, x in ((1, 0), (4, F(b, 2)), (1, b)))
    return next(F(i, 6) for i in range(-600, 601) if F(i, 6) + rise(-3) == times * (F(i, 6) + rise(1)))
