"""ข้อ 29 — from 13 to 30 April she eats 70 − 2 = 68 sweets in 17 days, 4 a day; from 2 January to 13 April (2567 is a leap year) is
30 + 29 + 31 + 13 = 103 days, so the jar held 70 + 412 = 482.

The answer is the starting count. ``check`` walks the calendar day by day."""

from fractions import Fraction

PARAMS = {'left1': 70, 'left2': 2, 'leap': True}
ANSWER = 482
VARIANTS = [{'leap': False}, {'left2': 19}, {'left1': 104, 'left2': 2}]


def solve(left1=70, left2=2, leap=True):
    feb = 29 if leap else 28
    per = Fraction(left1 - left2, 17)
    days = 30 + feb + 31 + 13
    v = left1 + per * days
    return int(v) if v.denominator == 1 else None


def check(left1=70, left2=2, leap=True):
    months = [31, 29 if leap else 28, 31, 30]
    cal = [(m + 1, d + 1) for m, n in enumerate(months) for d in range(n)]
    i13, i30 = cal.index((4, 13)), cal.index((4, 30))
    per = Fraction(left1 - left2, i30 - i13)
    if per.denominator != 1:
        return None
    eaten = int(per) * (i13 - cal.index((1, 2)) + 1)
    return left1 + eaten
