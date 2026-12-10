"""ข้อ 10 — for two bulbs: A 169 (buy one get one), B 168, C 2 × 140 × 1.07 × 0.6 = 179.76, D 2 × 145 × 0.6 × 0.95 = 165.30: D is cheapest
(option 4).

The answer is the cheapest shop. Prices are in satang. ``check`` prices each bulb with floats."""

from fractions import Fraction

PARAMS = {'a': 16900, 'b': (12000, 30), 'c': (14000, 7, 40), 'd': (14500, 40, 5)}
ANSWER = 4
VARIANTS = [{'a': 16000}, {'b': (11000, 30)}, {'c': (12000, 7, 40)}]


def solve(a=16900, b=(12000, 30), c=(14000, 7, 40), d=(14500, 40, 5)):
    costs = [Fraction(a), 2 * b[0] * Fraction(100 - b[1], 100),
             2 * c[0] * Fraction(100 + c[1], 100) * Fraction(100 - c[2], 100),
             2 * d[0] * Fraction(100 - d[1], 100) * Fraction(100 - d[2], 100)]
    return costs.index(min(costs)) + 1


def check(a=16900, b=(12000, 30), c=(14000, 7, 40), d=(14500, 40, 5)):
    one = [a / 2, b[0] * (1 - b[1] / 100), c[0] * (1 + c[1] / 100) * (1 - c[2] / 100), d[0] * (1 - d[1] / 100) * (1 - d[2] / 100)]
    two = [2 * x for x in one]
    return two.index(min(two)) + 1
