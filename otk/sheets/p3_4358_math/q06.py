"""ข้อ 6 — on 2 July she spent 15.00 + 45.50 = 60.50 baht (option 1).

The record is a list of (day of July, giver, income, spending). The answer is the day's total spending. ``check`` adds in satang."""

from fractions import Fraction

PARAMS = {'rows': [(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)], 'day': 2}
ANSWER = 60.5
VARIANTS = [{'day': 3}, {'day': 1}, {'rows': [(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75), (2, '', 0, 9.25)]}]


def solve(rows=[(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)], day=2):
    v = sum(Fraction(str(s)) for d, _, _, s in rows if d == day)
    return int(v) if v.denominator == 1 else float(v)


def check(rows=[(1, 'แม่', 40.0, 0), (1, '', 0, 12.25), (2, 'แม่', 50.0, 0), (2, '', 0, 15.0), (2, '', 0, 45.5), (3, 'พ่อ', 100.0, 0), (3, '', 0, 20.0), (3, '', 0, 13.75)], day=2):
    t = 0
    for d, _, _, s in rows:
        if d == day:
            t += round(s * 100)
    return t // 100 if t % 100 == 0 else t / 100
