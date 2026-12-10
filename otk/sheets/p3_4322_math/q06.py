"""ข้อ 6 — after the 13 January entries (35.00 on noodles, then 45.00 from her mother) the balance is 184.25 + 45.00 = 229.25 baht (option 4).

Each row is (income, spending). The answer is the balance after the last row. ``check`` keeps a running balance in satang."""

from fractions import Fraction

PARAMS = {'rows': [(100.0, 0), (80.0, 0), (0, 35.75), (75.0, 0), (0, 35.0), (45.0, 0)]}
ANSWER = 229.25
VARIANTS = [{'rows': [(100.0, 0), (80.0, 0), (0, 35.75), (75.0, 0), (0, 35.0), (45.0, 0), (0, 12.5)]}, {'rows': [(100.0, 0), (0, 40.25), (0, 35.0)]}, {'rows': [(50.0, 0), (0, 5.5), (20.0, 0), (0, 10.0)]}]


def solve(rows=[(100.0, 0), (80.0, 0), (0, 35.75), (75.0, 0), (0, 35.0), (45.0, 0)]):
    v = sum(Fraction(str(i)) - Fraction(str(s)) for i, s in rows)
    return int(v) if v.denominator == 1 else float(v)


def check(rows=[(100.0, 0), (80.0, 0), (0, 35.75), (75.0, 0), (0, 35.0), (45.0, 0)]):
    bal = 0
    for i, s in rows:
        bal += round(i * 100)
        bal -= round(s * 100)
    return bal // 100 if bal % 100 == 0 else bal / 100
