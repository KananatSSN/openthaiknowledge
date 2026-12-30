"""ข้อ 24 — x = −6 and x = 6 give f(−5) − 6f(7) = 42 and f(7) + 6f(−5) = 30, so f(−5) = 222/37 = 6 = 6/1 and m + n = 7.

``check`` tests the function g(1 + x) = (x² − x − x(x² + x))/(1 + x²) and reads off f(−5); x is the 6."""
from fractions import Fraction

PARAMS = {'x': 6}
ANSWER = 7
VARIANTS = [{'x': 3}]


def solve(x=6):
    # f(1 − x) = (x² + x + x(x² − x))/(1 + x²)
    v = Fraction(x * x + x + x * (x * x - x), 1 + x * x)
    return v.numerator + v.denominator


def check(x=6):
    def f(u):
        t = Fraction(u) - 1
        return (t * t - t - t * (t * t + t)) / (1 + t * t)
    assert all(f(1 + t) + t * f(1 - t) == t * t - t for t in range(-20, 21))
    v = f(1 - x)
    return v.numerator + v.denominator
