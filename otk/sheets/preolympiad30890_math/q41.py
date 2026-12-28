"""ข้อ 41 — 1/2 is rational but not an integer, so ก is false; integers and naturals are rational.

The answer lists the statements with a counterexample. ``check`` tests fractions with parts up to ``n``."""
from fractions import Fraction

PARAMS = {'n': 6}
ANSWER = 'ก'
VARIANTS = [{'n': 2}, {'n': 4}, {'n': 9}]


def solve(n=6):
    every_rational_is_integer = Fraction(1, n).denominator == 1
    # irrationals are real by definition, and k = k/1 makes integers and naturals rational
    truth = {'ก': every_rational_is_integer, 'ข': True, 'ค': True, 'ง': True}
    return ', '.join(k for k, t in truth.items() if not t)


def check(n=6):
    rationals = {Fraction(p, q) for p in range(-n, n + 1) for q in range(1, n + 1)}
    truth = {'ก': all(r.denominator == 1 for r in rationals),
             'ข': all(isinstance(k ** 0.5, float) for k in range(2, n + 2)),
             'ค': all(Fraction(k) in rationals for k in range(-n, n + 1)),
             'ง': all(Fraction(k) in rationals for k in range(1, n + 1))}
    return ', '.join(k for k, t in truth.items() if not t)
