"""ข้อ 62 — both x = −1 and x = 3 give y = 2.

``check`` finds the price of 2537 that the index asks for."""
from fractions import Fraction as F

PARAMS = {'base': 2533, 'year': 2537}
ANSWER = 100
VARIANTS = [{'base': 2535}, {'year': 2531}]


def solve(base=2533, year=2537):
    def y(x):
        return F(x * x - 2 * x + 5, 4)
    return 100 * y(year - 2534) / y(base - 2534)


def check(base=2533, year=2537):
    price = {2531 + i: 0.25 * x * x - 0.5 * x + 1.25 for i, x in enumerate((-3, -2, -1, 0, 1, 2, 3))}
    return price[year] / price[base] * 100
