"""ข้อ 8 — 2000 baht buys 2000/44.20 litres, enough for 2000·36/(44.20·54) ≈ 30.2 days: 30 full days.

The answer is the days. Prices are in satang. ``check`` drives day by day."""

from fractions import Fraction

PARAMS = {'day_km': 54, 'kmpl': 36, 'money': 200000, 'price': 4420}
ANSWER = 30
VARIANTS = [{'money': 300000}, {'kmpl': 30}, {'price': 3800}]


def solve(day_km=54, kmpl=36, money=200000, price=4420):
    return int(Fraction(money * kmpl, price * day_km))


def check(day_km=54, kmpl=36, money=200000, price=4420):
    fuel = Fraction(money, price)
    days = 0
    while fuel >= Fraction(day_km, kmpl):
        fuel -= Fraction(day_km, kmpl)
        days += 1
    return days
