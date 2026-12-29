"""ข้อ 4 — f³(x) = a³x/(b(1 + a + a²)x + 1) = (x/8)/(x/8 + 1): a = 1/2, b = 1/14 and a + b = 4/7.

``check`` composes f with exact fractions; the variant has 27 in place of 8."""
from fractions import Fraction

PARAMS = {'k': 8}
ANSWER = 4 / 7
VARIANTS = [{'k': 27}]


def solve(k=8):
    a = Fraction(1, round(k ** (1 / 3)))
    return float(a + Fraction(1, k) / (1 + a + a * a))


def check(k=8):
    for m in range(2, 10):
        for n in range(1, 200):
            a, b = Fraction(1, m), Fraction(1, n)

            def f(x):
                return a * x / (b * x + 1)
            if all(f(f(f(Fraction(x)))) == Fraction(x, x + k) for x in (1, 2, 5)):
                return float(a + b)
    raise ValueError('no solution')
