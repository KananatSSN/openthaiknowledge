"""ข้อ 33 — cos θ = 1 − (x − 1)/x = 1/x, so tan θ = √(x² − 1); at x = 2 it is √3.

``check`` starts from the half angle and rejects the other three expressions."""
from math import asin, sqrt, tan

PARAMS = {'x': 2}
ANSWER = 3 ** 0.5
VARIANTS = [{'x': 3}]


def solve(x=2):
    return sqrt(x * x - 1)


def check(x=2):
    value = tan(2 * asin(sqrt((x - 1) / (2 * x))))
    assert min(abs(value - w) for w in (x, 1 / x, sqrt(x * x - 1) / x)) > 1e-3
    return value
