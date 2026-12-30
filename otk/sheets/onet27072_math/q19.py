"""ข้อ 19 — 2 of the 10 marbles left are red: 1/5.

``check`` lists all orders of three draws; r is the number of red ones."""
from itertools import permutations

PARAMS = {'r': 4}
ANSWER = 0.2
TOL = 1e-09
VARIANTS = [{'r': 5}]


def solve(r=4):
    return (r - 2) / (6 + r)


def check(r=4):
    box = 'O' * 4 + 'B' * 4 + 'R' * r
    draws = [t for t in permutations(box, 3) if t[0] == t[1] == 'R']
    return sum(t[2] == 'R' for t in draws) / len(draws)

