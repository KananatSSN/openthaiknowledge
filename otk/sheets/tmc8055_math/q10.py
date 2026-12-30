"""ข้อ 10 — Copper loses 1/9 and zinc 1/7: c/9 + (24 − c)/7 = 26/9 gives c = 17.

``check`` tries whole kilograms; loss is the lost weight."""
from fractions import Fraction

PARAMS = {'loss': Fraction(26, 9)}
ANSWER = 17
VARIANTS = [{'loss': Fraction(28, 9)}]


def solve(loss=Fraction(26, 9)):
    return (Fraction(24, 7) - loss) / (Fraction(1, 7) - Fraction(1, 9))


def check(loss=Fraction(26, 9)):
    for c in range(25):
        if c * Fraction(100, 9) / 100 + (24 - c) * Fraction(100, 7) / 100 == loss:
            return c

