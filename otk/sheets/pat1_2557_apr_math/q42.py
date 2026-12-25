"""ข้อ 42 — the limit is the derivative of x f(x) at 3: f(3) + 3f′(3) = 2013, so f′(3) = 1902/3 = 634.

f(3) = ``f3`` and the limit is ``L``. ``check`` takes a function with that value and finds its slope from the limit."""
from fractions import Fraction

PARAMS = {'f3': 111, 'L': 2013}
ANSWER = 634
TOL = 1e-3
VARIANTS = [{'L': 111}, {'f3': 5, 'L': 11}, {'f3': -6, 'L': 0}]


def solve(f3, L):
    return Fraction(L - f3, 3)


def check(f3, L):
    h = 1e-6

    def quotient(s):
        f = lambda x: f3 + s * (x - 3) + (x - 3) ** 2
        q = lambda x: (x * f(x) - 3 * f3) / (x - 3)
        return (q(3 + h) + q(3 - h)) / 2
    zero, one = quotient(0.0), quotient(1.0)
    return (L - zero) / (one - zero)
