"""ข้อ 20 — π is irrational, 22/7 and 3.1416 are rational, and π is not 22/7: two statements are true.

``check`` tests the numbers with a very good value of π; fraction is the 22/7 of statements 2 and 4."""
from fractions import Fraction
from math import pi

PARAMS = {'fraction': Fraction(22, 7), 'claims': (1, 2, 3, 4)}
ANSWER = 2
VARIANTS = [{'fraction': Fraction(22, 7), 'claims': (1, 2, 4)}]


def solve(fraction=Fraction(22, 7), claims=(1, 2, 3, 4)):
    truth = {1: False, 2: True, 3: True, 4: False}
    return sum(truth[c] for c in claims)


def check(fraction=Fraction(22, 7), claims=(1, 2, 3, 4)):
    close = Fraction(pi).limit_denominator(5000)
    truth = {1: abs(float(close) - pi) == 0, 2: fraction.denominator > 0, 3: Fraction('3.1416') * 10000 == 31416,
             4: abs(float(fraction) - pi) < 1e-4}
    return sum(truth[c] for c in claims)

