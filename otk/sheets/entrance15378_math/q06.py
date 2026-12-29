"""ข้อ 6 — c = 2 and the slope 4 gives g = 4x − 2; f/g = x²/(2x − 1).

``check`` takes an exact small difference quotient."""
from fractions import Fraction as F

PARAMS = {'y': 2, 'at': 3}
ANSWER = 0.48
TOL = 1e-6
VARIANTS = [{'at': 2}, {'at': 5}]


def solve(y=2, at=3):
    a, b = 2 * y, -y
    return F(2 * y * at * (a * at + b) - y * at * at * a, (a * at + b) ** 2)


def check(y=2, at=3):
    def ratio(x):
        return y * x * x / (y + 2 * y * (x - 1))
    h = F(1, 10 ** 6)
    return float((ratio(at + h) - ratio(at - h)) / (2 * h))
