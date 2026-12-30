"""ข้อ 26 — 120, 80 and 60 baht can be paid exactly.

``check`` tries all numbers of coins and notes; p lists the prices."""
from itertools import product

PARAMS = {'p': (120, 90, 80, 60, 40)}
ANSWER = 3
VARIANTS = [{'p': (120, 90, 80, 60, 30)}]


def solve(p=(120, 90, 80, 60, 40)):
    sums = {5 * a + 10 * b + 50 * c for a, b, c in product(range(3), repeat=3)}
    return sum(v in sums for v in p)


def check(p=(120, 90, 80, 60, 40)):
    def pay(v, purse):
        return v == 0 or any(x <= v and pay(v - x, purse[k + 1:]) for k, x in enumerate(purse))
    return sum(pay(v, (50, 50, 10, 10, 5, 5)) for v in p)

