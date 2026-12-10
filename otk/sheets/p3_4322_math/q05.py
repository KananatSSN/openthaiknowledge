"""ข้อ 5 — the spending column holds 35.75 and 35.00: 70.75 baht in all (option 2).

Each row of the record is (income, spending). The answer is the total spending. ``check`` adds in satang."""

from fractions import Fraction

PARAMS = {'rows': [(100.0, 0), (80.0, 0), (0, 35.75), (75.0, 0), (0, 35.0), (45.0, 0)]}
ANSWER = 70.75
VARIANTS = [{'rows': [(100.0, 0), (80.0, 0), (0, 35.75), (75.0, 0), (0, 35.0), (45.0, 0), (0, 12.5)]}, {'rows': [(100.0, 0), (0, 40.25), (0, 35.0)]}, {'rows': [(50.0, 0), (0, 5.5), (0, 4.75), (0, 10.0)]}]


def solve(rows=[(100.0, 0), (80.0, 0), (0, 35.75), (75.0, 0), (0, 35.0), (45.0, 0)]):
    v = sum(Fraction(str(s)) for _, s in rows)
    return int(v) if v.denominator == 1 else float(v)


def check(rows=[(100.0, 0), (80.0, 0), (0, 35.75), (75.0, 0), (0, 35.0), (45.0, 0)]):
    t = sum(round(s * 100) for _, s in rows)
    return t // 100 if t % 100 == 0 else t / 100
