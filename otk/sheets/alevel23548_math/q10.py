"""ข้อ 10 — √3 + i = 2 cis 30°, and the ninth roots are 40° apart: 150° = 5π/6 is the one among the options.

``check`` raises each option to the power n."""
from cmath import rect
from fractions import Fraction
from math import pi

PARAMS = {'n': 9}
ANSWER = '2(cos 5π/6 + i sin 5π/6)'
VARIANTS = [{'n': 6}]
OPTIONS = {'π/2': Fraction(1, 2), '5π/9': Fraction(5, 9), '5π/6': Fraction(5, 6), '7π/6': Fraction(7, 6), '25π/18': Fraction(25, 18)}


def show(names):
    return ', '.join(f'2(cos {k} + i sin {k})' for k in names)


def solve(n=9):
    return show(k for k, a in OPTIONS.items() if ((a - Fraction(1, 6)) * n / 2).denominator == 1)


def check(n=9):
    w = complex(3 ** 0.5, 1) ** n
    return show(k for k, a in OPTIONS.items() if abs(rect(2, pi * a) ** n - w) < 1e-9 * abs(w))
