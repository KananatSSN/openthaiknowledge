"""ข้อ 19 — a + b + 1 = 0 and 3a + 2b + 1 = 0 give a = 1, b = −2, so f(−1) = −1 − 2 − 1 = −4.

``c`` = 1 is the coefficient of x. ``check`` tries whole a and b with difference quotients that are exact for a cubic."""
from fractions import Fraction

PARAMS = {'c': 1}
ANSWER = -4
VARIANTS = [{'c': 2}, {'c': -1}, {'c': 3}]


def solve(c):
    return -4 * c


def check(c):
    h = Fraction(1, 2)
    for a in range(-10, 11):
        for b in range(-10, 11):
            f = lambda x: a * x ** 3 + b * x * x + c * x
            D = lambda k: (f(1 + k) - f(1 - k)) / (2 * k)
            if f(1) == 0 and (4 * D(h) - D(2 * h)) / 3 == 0:
                return f(-1)
    return None
