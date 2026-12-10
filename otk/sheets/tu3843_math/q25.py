"""ข้อ 25 — 41,900 less 10% is 37,710; year one pays 18,600 and year two 12 × 1,240 = 14,880, leaving 4,230 over two months: 2,115.

The answer is the monthly payment in year three. ``check`` pays month by month."""

from fractions import Fraction

PARAMS = {'price': 41900, 'off': 10, 'm1': 1550, 'cut': 20, 'months3': 2}
ANSWER = 2115
VARIANTS = [{'months3': 3}, {'off': 5}, {'m1': 1500}]
TOL = 1e-6


def solve(price=41900, off=10, m1=1550, cut=20, months3=2):
    total = Fraction(price * (100 - off), 100)
    y1 = 12 * m1
    y2 = 12 * Fraction(m1 * (100 - cut), 100)
    v = (total - y1 - y2) / months3
    return int(v) if v.denominator == 1 else float(v)


def check(price=41900, off=10, m1=1550, cut=20, months3=2):
    left = price - price * off / 100
    for _ in range(12):
        left -= m1
    for _ in range(12):
        left -= m1 * (1 - cut / 100)
    v = left / months3
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
