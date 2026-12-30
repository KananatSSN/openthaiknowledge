"""ข้อ 14 — The girls as one block: 2! · 2!.

``check`` lists the seatings with one boy fixed; b is the number of boys 2."""
from itertools import permutations
from math import factorial

PARAMS = {'b': 2}
ANSWER = 4
VARIANTS = [{'b': 3}]


def solve(b=2):
    return factorial(b) * 2


def check(b=2):
    n = b + 2
    count = 0
    for p in permutations(range(1, n)):          # person 0 is a boy in a fixed chair, n − 2 and n − 1 are girls
        seats = (0,) + p
        gap = (seats.index(n - 1) - seats.index(n - 2)) % n
        count += gap in (1, n - 1)
    return count

