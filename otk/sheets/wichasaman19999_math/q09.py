"""ข้อ 9 — y′ = −6/(x + 1)² = −3/2 at x = 1, so y − 3 = −(3/2)(x − 1), i.e. 3x + 2y = 9.

The answer is the line as (A, B, C) for Ax + By = C in lowest integer terms. ``solve`` differentiates;
``check`` takes a numerical slope and rounds the coefficients."""

import math
from fractions import Fraction

PARAMS = {'k': 6, 'x0': 1}
ANSWER = (3, 2, 9)
VARIANTS = [{'x0': 2}, {'k': 4, 'x0': 3}, {'k': 12, 'x0': 0}]


def _norm(m, y0, x0):
    # y − y0 = m(x − x0) → −m x + y = y0 − m x0 → scale to integers with A > 0
    A, B, C = -m, Fraction(1), y0 - m * x0
    den = math.lcm(A.denominator, B.denominator, C.denominator)
    A, B, C = (int(v * den) for v in (A, B, C))
    g = math.gcd(math.gcd(A, B), C)
    s = -1 if A < 0 else 1
    return (s * A // g, s * B // g, s * C // g)


def solve(k=6, x0=1):
    y0 = Fraction(k, x0 + 1)
    m = Fraction(-k, (x0 + 1) ** 2)
    return _norm(m, y0, x0)


def check(k=6, x0=1):
    f = lambda x: k / (x + 1)
    h = 1e-6
    m = Fraction((f(x0 + h) - f(x0 - h)) / (2 * h)).limit_denominator(1000)
    return _norm(m, Fraction(f(x0)).limit_denominator(1000), x0)
