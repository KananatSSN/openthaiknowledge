"""ข้อ 16 — The left side is 4x/15 + 1/120 and the right side 3x/8 − 1/120, so 13x/120 = 1/60 and x = 2/13.

``check`` evaluates both sides at two points and joins them; last is the 1/5 at the end."""
from fractions import Fraction

PARAMS = {'last': Fraction(1, 5)}
ANSWER = Fraction(2, 13)
VARIANTS = [{'last': Fraction(1, 2)}]


def solve(last=Fraction(1, 5)):
    # the right side is 3x/8 − last/24
    return (Fraction(1, 120) + last / 24) / (Fraction(3, 8) - Fraction(4, 15))


def check(last=Fraction(1, 5)):
    def gap(x):
        left = (x + (x + (x + Fraction(1, 2)) / 3) / 4) / 5
        return left - (x - (x - (x - last) / 4) / 3) / 2
    a, b = gap(Fraction(0)), gap(Fraction(1))
    return a / (a - b)

