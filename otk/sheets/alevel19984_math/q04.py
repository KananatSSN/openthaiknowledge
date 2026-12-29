"""ข้อ 4 — f(x) = x(18,000 − 200(x − 70)) = 32,000x − 200x²: the parabola opens downward with its vertex at x = 80.

The answer is the x of the vertex. ``check`` compares prices in steps of 0.1 baht."""
from fractions import Fraction

PARAMS = {'price': 70, 'members': 18000, 'drop': 200}
ANSWER = 80
VARIANTS = [{'price': 50}, {'members': 15000}, {'drop': 150, 'members': 12000}]


def solve(price=70, members=18000, drop=200):
    return (Fraction(members, drop) + price) / 2


def check(price=70, members=18000, drop=200):
    def income(k):                               # price of k/10 baht, times 100
        return k * (10 * members - drop * (k - 10 * price))
    return Fraction(max(range(3000), key=income), 10)
