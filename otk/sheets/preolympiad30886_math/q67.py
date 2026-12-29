"""ข้อ 67 — Cost 50 baht, income 8·15 = 120 baht, profit 70/50 = 140%.

``check`` works per litre of juice."""
from fractions import Fraction

PARAMS = {'cost': 10, 'water': 3, 'juice': 5, 'price': 15}
ANSWER = 140
VARIANTS = [{'price': 10}, {'water': 5}, {'cost': 20, 'juice': 6, 'price': 24}]


def solve(cost=10, water=3, juice=5, price=15):
    spent = cost * juice
    return Fraction(100 * (price * (water + juice) - spent), spent)


def check(cost=10, water=3, juice=5, price=15):
    income = price * (1 + water / juice)
    return (income / cost - 1) * 100
