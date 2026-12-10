"""ข้อ 1.32 — 6½ icons are 325 cars; 2 hours at 10 baht each: 6,500 baht.

The answer is the takings. ``check`` charges car by car."""

from fractions import Fraction

PARAMS = {'icons': (13, 2), 'per': 50, 'hours': 2, 'rate': 10}
ANSWER = 6500
VARIANTS = [{'hours': 3}, {'rate': 20}, {'icons': (11, 2)}]


def solve(icons=(13, 2), per=50, hours=2, rate=10):
    v = Fraction(*icons) * per * hours * rate
    return int(v) if v.denominator == 1 else float(v)


def check(icons=(13, 2), per=50, hours=2, rate=10):
    cars = int(icons[0] / icons[1] * per)
    return sum(hours * rate for _ in range(cars))
