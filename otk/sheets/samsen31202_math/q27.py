"""ข้อ 27 — the phone is 2/3 of the remaining 3/5, i.e. 2/5 of her money: 21000 means 52500 at first, and 7% of it is 3675.

The answer is 7% of her first money. ``check`` tries amounts."""

from fractions import Fraction

PARAMS = {'f1': (2, 5), 'f2': (2, 3), 'phone': 21000, 'pct': 7}
ANSWER = 3675
VARIANTS = [{'pct': 10}, {'phone': 18000}, {'f1': (1, 4)}]


def solve(f1=(2, 5), f2=(2, 3), phone=21000, pct=7):
    x = phone / ((1 - Fraction(*f1)) * Fraction(*f2))
    v = x * pct / 100
    return int(v) if v.denominator == 1 else float(v)


def check(f1=(2, 5), f2=(2, 3), phone=21000, pct=7):
    for x in range(1, 10 ** 6):
        rest = x - Fraction(x * f1[0], f1[1])
        if rest * f2[0] / f2[1] == phone:
            v = Fraction(x * pct, 100)
            return int(v) if v.denominator == 1 else float(v)
    return None
