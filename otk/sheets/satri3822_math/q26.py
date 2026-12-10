"""ข้อ 26 — with x one-baht coins there are 2x/3 fives and x/6 tens: 6x = 324, x = 54, so 54 + 36 + 9 = 99 coins.

The answer is the coins. ``check`` tries counts."""

from fractions import Fraction

PARAMS = {'f5': (2, 3), 'f10': (1, 4), 'total': 324}
ANSWER = 99
VARIANTS = [{'total': 648}, {'f10': (1, 2), 'total': 414}, {'total': 432}]


def solve(f5=(2, 3), f10=(1, 4), total=324):
    a = Fraction(*f5)
    b = a * Fraction(*f10)
    x = total / (1 + 5 * a + 10 * b)
    v = x * (1 + a + b)
    return int(v) if v.denominator == 1 else float(v)


def check(f5=(2, 3), f10=(1, 4), total=324):
    for x in range(1, 10 ** 4):
        f = Fraction(x * f5[0], f5[1])
        t = f * f10[0] / f10[1]
        if f.denominator == 1 and t.denominator == 1 and x + 5 * f + 10 * t == total:
            return int(x + f + t)
    return None
