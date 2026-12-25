"""ข้อ 40 — (f(1) − f(−1))/2 = 1 + a = −2, a = −3; the limit is 2f′(3) = 2(27 − 3) = 48.

``rate`` is the −2, ``area`` the integral and ``at`` the 3. ``check`` finds a and b from trial values and takes a small h."""
from fractions import Fraction

PARAMS = {'rate': -2, 'area': 2, 'at': 3}
ANSWER = 48
TOL = 1e-6
VARIANTS = [{'at': 1}, {'rate': 5}, {'rate': 0, 'area': 7, 'at': -2}]


def solve(rate, area, at):
    return 2 * (3 * at * at + rate - 1)


def check(rate, area, at):
    F = lambda a, b: (lambda x: x ** 3 + a * x + b)
    mean = lambda a: Fraction(F(a, 0)(1) - F(a, 0)(-1), 2)
    a = Fraction(rate - mean(0)) / (mean(1) - mean(0))
    whole = lambda b: Fraction(F(a, b)(-1) + 4 * F(a, b)(0) + F(a, b)(1)) / 3
    b = (area - whole(0)) / (whole(1) - whole(0))
    f, h = F(a, b), Fraction(1, 10 ** 5)
    return float((f(at + h) - f(at - h)) / h)
