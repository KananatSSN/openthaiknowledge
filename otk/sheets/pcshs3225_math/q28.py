"""ข้อ 3.2.2 — for 15 km Pipo charges 95 + 12 = 107 and Kawin 21 + 98 = 119: 12 baht apart.

The answer is the difference. ``check`` adds the fare kilometre by kilometre."""

from fractions import Fraction

PARAMS = {'km': 15}
ANSWER = 12
VARIANTS = [{'km': 20}, {'km': 10}, {'km': 30}]


def solve(km=15):
    def pipo(d):
        if d <= 2:
            return Fraction(35)
        if d <= 12:
            return 35 + 6 * (d - 2)
        return 35 + 60 + 4 * (d - 12)
    kawin = lambda d: 21 + 7 * (d - 1) if d >= 1 else Fraction(21)
    v = abs(kawin(Fraction(km)) - pipo(Fraction(km)))
    return int(v) if v.denominator == 1 else float(v)


def check(km=15):
    p = 35 + sum(6 if 2 < k <= 12 else 4 for k in range(3, km + 1))
    q = 21 + 7 * (km - 1)
    return abs(q - p)
