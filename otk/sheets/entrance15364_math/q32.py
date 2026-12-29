"""ข้อ 32 — red is 1/6, so 144 sweets in all; white is 1/4, 36, and green 84.

``check`` tries the numbers of white and green."""
from fractions import Fraction as F

PARAMS = {'red': 24, 'wg': F(5, 6), 'gr': F(3, 4)}
ANSWER = 84
VARIANTS = [{'gr': F(2, 3)}, {'red': 12}]


def solve(red=24, wg=F(5, 6), gr=F(3, 4)):
    total = red / (1 - wg)
    return total * gr - red


def check(red=24, wg=F(5, 6), gr=F(3, 4)):
    return next(g for g in range(1, 400) for w in range(1, 400)
                if (w + g) * wg.denominator == wg.numerator * (w + g + red)
                and (g + red) * gr.denominator == gr.numerator * (w + g + red))
