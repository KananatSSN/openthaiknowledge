"""ข้อ 4 — The 500-baht gifts are 10,000 − 8,500 = 1,500 baht.

``check`` tries the missing bar; t is the 10,000 baht."""
from fractions import Fraction

PARAMS = {'t': 10000}
ANSWER = 25
VARIANTS = [{'t': 12500}]


def solve(t=10000):
    return 3 + 5 + 10 + 4 + Fraction(t - 8500, 500)


def check(t=10000):
    bars = {200: 3, 300: 5, 400: 10, 600: 4}
    for n in range(100):
        bars[500] = n
        if sum(k * v for k, v in bars.items()) == t:
            return sum(bars.values())
    return None

