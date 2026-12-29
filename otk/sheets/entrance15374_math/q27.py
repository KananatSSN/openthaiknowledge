"""ข้อ 27 — f′(0) = (0 − a)/1 = −a, so a = 2; f(1) = 2 and f′(1) = (2·1 − 2·2)/1 = −2, so the sum is 0.

``check`` finds a from the measured slope at 0."""
from fractions import Fraction

PARAMS = {'slope': -2, 'at': 1}
ANSWER = 0
VARIANTS = [{'at': 2}, {'slope': -3}]
TOL = 1e-6


def solve(slope=-2, at=1):
    a = -slope
    b = a * at - 1
    return Fraction(at * at + 1, b) + Fraction(2 * at * b - a * (at * at + 1), b * b)


def check(slope=-2, at=1):
    h = 1e-5

    def f(a, x):
        return (x * x + 1) / (a * x - 1)
    (a,) = [a for a in range(-9, 10) if abs((f(a, h) - f(a, -h)) / (2 * h) - slope) < 1e-4]
    return f(a, at) + (f(a, at + h) - f(a, at - h)) / (2 * h)
