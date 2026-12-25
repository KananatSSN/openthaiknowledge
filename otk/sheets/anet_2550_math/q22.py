"""ข้อ 22 — y = x((x − 1)² + 1) ≥ 0, so the area is 64 − 128/3 + 16 = 112/3 ≈ 37.33, as the key says. It is not among the choices.

4 is ``b``. ``check`` uses Simpson's rule, exact for a cubic."""
from fractions import Fraction

PARAMS = {'b': 4}
ANSWER = Fraction(112, 3)
VARIANTS = [{'b': 1}, {'b': 2}, {'b': 3}]


def solve(b):
    return Fraction(b ** 4, 4) - Fraction(2 * b ** 3, 3) + b * b


def check(b):
    f = lambda x: x ** 3 - 2 * x * x + 2 * x
    assert all(f(Fraction(b * k, 100)) >= 0 for k in range(101))
    return Fraction(b, 6) * (f(0) + 4 * f(Fraction(b, 2)) + f(b))
