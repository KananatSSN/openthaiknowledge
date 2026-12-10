"""ข้อ 5 — with x ten-baht coins there are x/4 fives and x/2 ones: 11.75x = 235, x = 20, so 20 + 5 + 10 = 35 coins.

The answer is the number of coins. ``check`` tries counts of ten-baht coins."""

from fractions import Fraction

PARAMS = {'total': 235, 'ones_per_five': 2, 'fives_per_ten': (1, 4)}
ANSWER = 35
VARIANTS = [{'total': 470}, {'ones_per_five': 3, 'total': 240}, {'fives_per_ten': (1, 2), 'total': 210}]


def solve(total=235, ones_per_five=2, fives_per_ten=(1, 4)):
    f = Fraction(*fives_per_ten)
    per_ten = 10 + 5 * f + ones_per_five * f
    x = total / per_ten
    v = x * (1 + f + ones_per_five * f)
    return int(v) if v.denominator == 1 else None


def check(total=235, ones_per_five=2, fives_per_ten=(1, 4)):
    for x in range(1, 1000):
        five = Fraction(x * fives_per_ten[0], fives_per_ten[1])
        one = ones_per_five * five
        if five.denominator == 1 and 10 * x + 5 * five + one == total:
            return int(x + five + one)
    return None
