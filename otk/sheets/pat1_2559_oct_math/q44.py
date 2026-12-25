"""ข้อ 44 — replacing x by 1/x gives a second equation; together f(x) = x + 1/x, so f(3/4) = 25/12 and a + b = 37.

The equation is k f(x) − f(1/x) = x + 1/x. ``check`` solves the pair of equations at this x by Cramer's rule."""
from fractions import Fraction

PARAMS = {'x': Fraction(3, 4), 'k': 2}
ANSWER = 37
VARIANTS = [{'x': Fraction(-2, 3)}, {'k': 3}, {'x': Fraction(5, 2), 'k': 4}]


def solve(x, k):
    v = abs((x + 1 / x) / (k - 1))
    return v.numerator + v.denominator


def check(x, k):
    r = lambda t: t + 1 / t
    u, w = r(x), r(1 / x)                                # k f(x) − f(1/x) = u, −f(x) + k f(1/x) = w
    fx, fy = (k * u + w) / (k * k - 1), (k * w + u) / (k * k - 1)
    assert k * fx - fy == u and k * fy - fx == w
    return abs(fx).numerator + abs(fx).denominator
