"""ข้อ 44 — f = M − 2(x − 1)², so f(−1) + f(3) = 2M − 16 = 0 and M = 8.

``c`` and ``total`` are the −4 and 0. ``check`` adds up f″ in small steps from x = 1."""
from fractions import Fraction

PARAMS = {'c': -4, 'total': 0}
ANSWER = 8
VARIANTS = [{'c': -1}, {'total': 10}, {'c': -6, 'total': -4}]


def solve(c, total):
    return Fraction(total, 2) - 2 * c


def check(c, total):
    def fall(x):                                          # f(x) − f(1), trapezium rule on f′
        h, v, y = Fraction(x - 1, 100), Fraction(0), Fraction(0)
        for _ in range(100):
            y += h * (v + (v + c * h)) / 2
            v += c * h
        return y
    return (total - fall(-1) - fall(3)) / 2
