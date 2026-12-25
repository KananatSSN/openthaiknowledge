"""ข้อ 19 — b = −2a/3, c = −a/3 and F(0, 1) = −a/3 = 1, so f(x) = −3x² + 2x + 1. F(1, 2) = −3 and F(2, 3) = −13 (ก); the derivative of
f(x)/x² is (−2x − 2)/x³ (ข is wrong): only ก.

F(0, t) = F(1, t) + J with J > 0; ``add`` is the 10 and ``top`` the coefficients of the numerator in ข. ``check`` finds f by
trial and differentiates numerically."""
from fractions import Fraction

PARAMS = {'J': 1, 'add': 10, 'top': (-3, -2, -2)}
ANSWER = 'ก'
VARIANTS = [{'top': (0, -2, -2)}, {'J': 2}, {'add': 5}]


def solve(J, add, top):
    a = -3 * J                                           # f = J(−3x² + 2x + 1)
    F = lambda u, v: Fraction(a * (v ** 3 - u ** 3), 3) + J * (v * v - u * u) + J * (v - u)
    return ('ก' if F(1, 2) == F(2, 3) + add else '') + ('ข' if tuple(top) == (0, -2 * J, -2 * J) else '') or 'ไม่มี'


def check(J, add, top):
    simpson = lambda f, u, v: Fraction(v - u, 6) * (f(Fraction(u)) + 4 * f(Fraction(u + v, 2)) + f(Fraction(v)))
    shape = lambda x: (x - 1) * (3 * x + 1)              # a root at 1 and the top at 1/3 put the other root at −1/3
    k = J / simpson(shape, 0, 1)
    f = lambda x: k * shape(x)
    h = Fraction(1, 10 ** 6)
    q = lambda x: f(x) / (x * x)
    same = all(abs((q(x + h) - q(x - h)) / (2 * h) - ((top[0] * x + top[1]) * x + top[2]) / x ** 3) < Fraction(1, 10 ** 6)
               for x in (Fraction(1), Fraction(2), Fraction(-3), Fraction(5, 2)))
    return ('ก' if simpson(f, 1, 2) == simpson(f, 2, 3) + add else '') + ('ข' if same else '') or 'ไม่มี'
