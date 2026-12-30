"""ข้อ 17 — The first root is √(3⁶) = 27 and the second √(3²) = 3, so 9.

``check`` uses exact fractions; e is the 10 in 3¹⁰ of the first root."""
from fractions import Fraction

PARAMS = {'e': 10}
ANSWER = 9
VARIANTS = [{'e': 12}]


def solve(e=10):
    return 3 ** ((e + 9 - 13) // 2 - 1)


def check(e=10):
    a = Fraction(2 ** 13 * 3 ** e * 3 ** 9, 6 ** 3 * 6 ** 10)
    b = Fraction(3 ** 2 * 3 ** 6 * 3 ** 4, 3 ** 10)
    return next(k for k in range(1, 1000) if k * k * b == a)

