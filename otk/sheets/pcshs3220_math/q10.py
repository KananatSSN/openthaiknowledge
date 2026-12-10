"""ข้อ 10 — with x one-baht coins there are 3x/4 fives and 3x/8 tens: 8.5x = 204, x = 24, so 24 + 18 + 9 = 51 coins.

The answer is the number of coins. ``check`` tries counts of one-baht coins."""

from fractions import Fraction

PARAMS = {'f5': (3, 4), 'f10': (1, 2), 'total': 204}
ANSWER = 51
VARIANTS = [{'total': 408}, {'f10': (1, 3), 'total': 174}, {'f5': (1, 2), 'total': 144}]


def solve(f5=(3, 4), f10=(1, 2), total=204):
    per = 1 + 5 * Fraction(*f5) + 10 * Fraction(*f5) * Fraction(*f10)
    x = total / per
    v = x * (1 + Fraction(*f5) + Fraction(*f5) * Fraction(*f10))
    return int(v) if v.denominator == 1 else float(v)


def check(f5=(3, 4), f10=(1, 2), total=204):
    for x in range(1, 10 ** 4):
        five = Fraction(x) * Fraction(*f5)
        ten = five * Fraction(*f10)
        if five.denominator == 1 and ten.denominator == 1 and x + 5 * five + 10 * ten == total:
            return int(x + five + ten)
    return None
