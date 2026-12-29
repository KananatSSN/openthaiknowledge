"""ข้อ 6 — At x baht the shop sells 100 − 10(x − 20) = 300 − 10x pieces, so f(x) = 300x − 10x².

``check`` recovers the coefficients from three prices."""
from fractions import Fraction

PARAMS = {'price': 20, 'sold': 100, 'drop': 10}
ANSWER = 'f(x) = 300x − 10x²'
VARIANTS = [{'price': 25}, {'sold': 150}, {'drop': 4}]


def solve(price=20, sold=100, drop=10):
    return f'f(x) = {sold + drop * price}x − {drop}x²'


def check(price=20, sold=100, drop=10):
    y = [(price + k) * (sold - drop * k) for k in range(3)]
    second = Fraction(y[2] - 2 * y[1] + y[0], 2)
    first = y[1] - y[0] - second * (2 * price + 1)
    assert y[0] == first * price + second * price ** 2
    return f'f(x) = {first}x − {-second}x²'
