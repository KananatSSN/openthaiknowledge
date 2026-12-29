"""ข้อ 56 — cot A + cot B + cot C = (a² + b² + c²)/(4 · area) = 590/336 = 295/168, so m + n = 463.

``check`` adds the three cotangents from the cosine rule."""
from fractions import Fraction
from math import acos, isqrt, tan

PARAMS = {'sides': (13, 14, 15)}
ANSWER = 463
VARIANTS = [{'sides': (5, 12, 13)}]


def solve(sides=(13, 14, 15)):
    a, b, c = sides
    k = isqrt((a + b + c) * (-a + b + c) * (a - b + c) * (a + b - c))
    value = Fraction(a * a + b * b + c * c, k)
    return value.numerator + value.denominator


def check(sides=(13, 14, 15)):
    a, b, c = sides
    total = sum(1 / tan(acos((y * y + z * z - x * x) / (2 * y * z))) for x, y, z in ((a, b, c), (b, c, a), (c, a, b)))
    value = Fraction(total).limit_denominator(1000)
    assert abs(total - value) < 1e-9
    return value.numerator + value.denominator
