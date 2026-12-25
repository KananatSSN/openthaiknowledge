"""ข้อ 24 — f′ has the sign of (3x + 7)(x + 5): the least value is f(−7/3) = −2/7; f(−4) = 3/2, and f stays below 1 far out.

``e`` is the end −4, at least −5. The answer is the two ends of the range (with e = −3 the upper one is not reached). ``check`` samples x."""
from fractions import Fraction

PARAMS = {'e': -4}
ANSWER = (Fraction(-2, 7), Fraction(3, 2))
TOL = 1e-5
VARIANTS = [{'e': -5}, {'e': -3}, {'e': Fraction(-9, 2)}]


def f(x):
    return (x * x + 4 * x + 3) / (x * x + 7 * x + 14)


def solve(e):
    return f(Fraction(-7, 3)), max(f(Fraction(e)), 1)


def check(e):
    values = [f(float(e) + k / 2000) for k in range(20001)] + [f(10.0 ** k) for k in range(1, 9)]
    return min(values), max(values)
