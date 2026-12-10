"""ข้อ 22 — two bags for 600 baht sold for 420 + 330 = 750: a 25% profit.

The answer is the profit in percent. ``check`` works in satang."""

PARAMS = {'cost': 600, 'sales': (420, 330)}
ANSWER = 25.0
VARIANTS = [{'cost': 500}, {'sales': (300, 300)}, {'cost': 800, 'sales': (500, 400)}]
TOL = 1e-9


def solve(cost=600, sales=(420, 330)):
    return (sum(sales) - cost) / cost * 100


def check(cost=600, sales=(420, 330)):
    c = cost * 100
    s = sum(x * 100 for x in sales)
    return (s - c) * 100 / c
