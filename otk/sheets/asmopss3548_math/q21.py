"""ข้อ 21 — (1 + i)⁴⁰⁵⁶ = (2i)²⁰²⁸ = 2²⁰²⁸, since 2028 is a multiple of 4: 1/(1 + 1).

``check`` multiplies exactly in Gaussian integers."""
from fractions import Fraction

PARAMS = {'k': 1}                               # k·2²⁰²⁸ over the power
ANSWER = 0.5
VARIANTS = [{'k': 3}]


def solve(k=1):
    assert 2028 % 4 == 0
    return 1 / (1 + k)


def check(k=1):
    a, b = 1, 0
    for _ in range(4056):
        a, b = a - b, a + b
    assert b == 0
    return float(1 / (1 + Fraction(k * 2 ** 2028, a)))
