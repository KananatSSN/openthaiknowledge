"""ข้อ 103 — Near −2 the quotient is (−3x − 2 − 4)/(2 + x) = −3.

``check`` evaluates on both sides; k is the 3 in |kx + 2k − 4|."""
from fractions import Fraction

PARAMS = {'k': 3}
ANSWER = -3
VARIANTS = [{'k': 5}]


def solve(k=3):
    return -k


def check(k=3):
    values = {(abs(k * x + 2 * k - 4) - 4) / (2 - abs(x)) for h in (Fraction(1, 1000), Fraction(-1, 1000)) for x in [-2 + h]}
    assert len(values) == 1
    return float(values.pop())
