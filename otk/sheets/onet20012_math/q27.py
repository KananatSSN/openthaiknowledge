"""ข้อ 27 — Each 4 months pay 1%: 30,000(1.01² − 1) = 603 baht.

``check`` adds the interest twice."""
from fractions import Fraction

PARAMS = {'money': 30000, 'rate': 3, 'months': 8}
ANSWER = 603
VARIANTS = [{'money': 50000}, {'rate': 6}, {'months': 12}]


def solve(money=30000, rate=3, months=8):
    return money * ((1 + Fraction(rate, 300)) ** (months // 4) - 1)


def check(money=30000, rate=3, months=8):
    now = Fraction(money)
    for _ in range(0, months, 4):
        now += now * rate * 4 / 1200
    return now - money
