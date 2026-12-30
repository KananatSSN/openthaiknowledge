"""ข้อ 29 — The plane cuts off a prism with the legs 5 and 6.

``check`` adds thin slices; h is the 4 cm of the front line."""
from fractions import Fraction

PARAMS = {'h': 4}
ANSWER = 850
VARIANTS = [{'h': 6}]


def solve(h=4):
    return 1000 - 10 * Fraction(5 * (10 - h), 2)


def check(h=4):
    n, total = 1000, 0.0
    for k in range(n):
        y = 10 * (k + 0.5) / n                    # from the front to the back
        total += 10 * min(10, h + (10 - h) * y / 5) * 10 / n
    return round(total, 6)

