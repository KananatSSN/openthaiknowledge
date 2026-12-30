"""ข้อ 21 — (n + 1)(n!)² = 5 · 2(n!)² gives n = 9, and C(9, 2) · 9 + C(9, 3) = 408.

``check`` counts the patterns of boys and girls in a row; k is the factor 5."""
from itertools import combinations
from math import comb

PARAMS = {'k': 5}
ANSWER = 408
VARIANTS = [{'k': 4}]


def solve(k=5):
    n = 2 * k - 1
    return comb(n, 2) * n + comb(n, 3)


def check(k=5):
    for n in range(2, 11):
        apart = other = 0
        for seats in combinations(range(2 * n), n):
            if all(b - a > 1 for a, b in zip(seats, seats[1:])):
                apart += 1
                other += all(b - a == 2 for a, b in zip(seats, seats[1:]))
        if apart == k * other:
            children = 'b' * n + 'g' * n
            return sum([children[i] for i in t].count('b') >= 2 for t in combinations(range(2 * n), 3))
    raise ValueError('no n')
