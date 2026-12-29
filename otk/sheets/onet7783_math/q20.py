"""ข้อ 20 — XS, S and M are 8 + 16 + 10 = 34 of 50: 17/25.

``check`` uses the larger sizes."""
from fractions import Fraction

PARAMS = {'people': (8, 16, 10, 11, 5), 'upto': 3}
ANSWER = Fraction(17, 25)
VARIANTS = [{'upto': 2}, {'upto': 4}, {'people': (5, 10, 20, 10, 5)}]


def solve(people=(8, 16, 10, 11, 5), upto=3):
    return Fraction(sum(people[:upto]), sum(people))


def check(people=(8, 16, 10, 11, 5), upto=3):
    sizes = [k for k, n in enumerate(people, 1) for _ in range(n)]
    return 1 - Fraction(sum(k > upto for k in sizes), len(sizes))
