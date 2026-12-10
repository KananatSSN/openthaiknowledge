"""ข้อ 18 — circumference is proportional to the radius, so A's is half of B's (option 1).

The answer is A's circumference over B's when A's radius is k times B's. ``check`` measures two circles."""

from fractions import Fraction

PARAMS = {'k': '1/2'}
ANSWER = 0.5
VARIANTS = [{'k': '1/3'}, {'k': '2'}, {'k': '3/4'}]
TOL = 1e-12


def solve(k='1/2'):
    v = Fraction(k)
    return int(v) if v.denominator == 1 else float(v)


def check(k='1/2'):
    import math
    rb = 7.0
    ra = rb * float(Fraction(k))
    return (2 * math.pi * ra) / (2 * math.pi * rb)
