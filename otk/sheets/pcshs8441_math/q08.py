"""ข้อ 8 — 450 in the ratio 2 : 3 : 4 is 100, 150, 200: the eldest gets 100 more than the youngest.

The answer is the difference. ``check`` hands out the money one share at a time."""

from fractions import Fraction

PARAMS = {'money': 450, 'r': (2, 3, 4)}
ANSWER = 100
VARIANTS = [{'money': 900}, {'r': (1, 2, 6)}, {'r': (3, 4, 5), 'money': 600}]


def solve(money=450, r=(2, 3, 4)):
    v = Fraction(money * (r[-1] - r[0]), sum(r))
    return int(v) if v.denominator == 1 else float(v)


def check(money=450, r=(2, 3, 4)):
    unit = next(u for u in range(1, money + 1) if u * sum(r) == money)
    return unit * r[-1] - unit * r[0]
