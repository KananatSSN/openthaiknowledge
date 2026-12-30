"""ข้อ 30 — a₁ moves to the sixth place when it is larger than a₂, …, a₆ but smaller than a₇: 10!(1/6 − 1/7) = 86400.

``check`` counts by the value of a₁; n is the 10 and place the 6."""
from itertools import permutations
from math import comb, factorial

PARAMS = {'n': 10, 'place': 6}
ANSWER = 86400
VARIANTS = [{'n': 7, 'place': 4}]


def solve(n=10, place=6):
    return factorial(n) // place - factorial(n) // (place + 1)


def check(n=10, place=6):
    # a₁ = v: place − 1 smaller numbers behind it, then a larger one, then anything
    total = sum(comb(v - 1, place - 1) * factorial(place - 1) * (n - v) * factorial(n - place - 1) for v in range(1, n + 1))
    if n <= 7:
        moved = 0
        for p in permutations(range(n)):
            row = list(p)
            for i in range(n - 1):
                if row[i] > row[i + 1]:
                    row[i], row[i + 1] = row[i + 1], row[i]
            moved += row[place - 1] == p[0]
        assert moved == total
    return total
