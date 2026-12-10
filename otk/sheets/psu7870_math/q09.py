"""ข้อ 9 — a and b are the roots of x² − 6x − 10: a/b + b/a = (36 + 20)/(−10) = −28/5 and (a/b)(b/a) = 1, so 5x² + 28x + 5 = 0.

The answer is the coefficients (x², x, 1) in lowest whole terms. ``p, q`` from a² = pa + q. ``solve`` uses Vieta; ``check`` finds the
roots numerically."""

from fractions import Fraction

PARAMS = {'p': 6, 'q': 10}
ANSWER = (5, 28, 5)
VARIANTS = [{'q': 7}, {'p': 4, 'q': 5}, {'p': 2}]


def solve(p=6, q=10):
    S, P = Fraction(p), Fraction(-q)
    s = (S * S - 2 * P) / P
    return (s.denominator, -s.numerator, s.denominator)


def check(p=6, q=10):
    import numpy as np
    a, b = np.roots([1, -p, -q]).real
    s = Fraction(a / b + b / a).limit_denominator(10000)
    return (s.denominator, -s.numerator, s.denominator)
