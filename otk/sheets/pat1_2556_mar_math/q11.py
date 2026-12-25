"""ข้อ 11 — f(−1/3) = −3, f(−3) = ½ − 1/3 = 1/6 and f(1/6) = 6.

``x`` is the −1/3. ``check`` follows the value as a pair (numerator, denominator)."""
from fractions import Fraction

PARAMS = {'x': Fraction(-1, 3)}
ANSWER = 6
VARIANTS = [{'x': Fraction(1, 4)}, {'x': 2}, {'x': Fraction(-5, 2)}]


def solve(x):
    f = lambda t: 1 / Fraction(t) if abs(t) < Fraction(1, 2) else Fraction(1, 2) + 1 / Fraction(t)
    return f(f(f(x)))


def check(x):
    p, q = Fraction(x).numerator, Fraction(x).denominator
    for _ in range(3):
        p, q = (q, p) if 2 * abs(p) < abs(q) else (p + 2 * q, 2 * p)
    return Fraction(p, q)
