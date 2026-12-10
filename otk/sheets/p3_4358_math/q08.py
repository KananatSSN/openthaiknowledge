"""ข้อ 8 — income 190.00 less spending 106.50 is 83.50 baht (option 3).

The record is a list of (day of July, giver, income, spending). The answer is income − spending over the three days. ``check`` keeps a running balance in satang."""

from fractions import Fraction

PARAMS = {'rows': [(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)]}
ANSWER = 83.5
VARIANTS = [{'rows': [(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75), (3, '', 0, 9.25)]}, {'rows': [(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5)]}, {'rows': [(1, 'แม่', 12.75, 0), (2, '', 0, 5.5)]}]


def solve(rows=[(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)]):
    v = sum(Fraction(str(i)) - Fraction(str(s)) for _, _, i, s in rows)
    return int(v) if v.denominator == 1 else float(v)


def check(rows=[(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)]):
    bal = 0
    for _, _, i, s in rows:
        bal += round(i * 100) - round(s * 100)
    return bal // 100 if bal % 100 == 0 else bal / 100
