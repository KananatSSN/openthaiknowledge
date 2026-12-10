"""ข้อ 2 — 423 baht 75 satang is 423.75 baht (option 3).

The answer is baht + satang/100. ``check`` builds the decimal string."""

from fractions import Fraction

PARAMS = {'baht': 423, 'satang': 75}
ANSWER = 423.75
VARIANTS = [{'satang': 5}, {'baht': 1250}, {'baht': 7, 'satang': 50}]


def solve(baht=423, satang=75):
    v = baht + Fraction(satang, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(baht=423, satang=75):
    return float(f'{baht}.{satang:02d}')
