"""ข้อ 24 — beside the 4th child's seat are 2 of the 9 others: 7/9 (the seats are in a ring).

``n`` is the 10. ``check`` lists the seats of all five children."""
from fractions import Fraction
from itertools import permutations

PARAMS = {'n': 10}
ANSWER = Fraction(7, 9)
VARIANTS = [{'n': 5}, {'n': 7}, {'n': 8}]


def solve(n):
    return Fraction(n - 3, n - 1)


def check(n):
    good = total = 0
    for seats in permutations(range(n), 5):
        good += (seats[3] - seats[4]) % n not in (1, n - 1)
        total += 1
    return Fraction(good, total)
