"""ข้อ 30 — one person from each room, a boy or a girl; at least 4 boys means all boys or exactly one girl.

``check`` lists every group of five from the ten."""
from itertools import combinations
from math import comb

PARAMS = {'rooms': 5, 'least': 4}
ANSWER = 6
VARIANTS = [{'least': 3}, {'rooms': 6}]


def solve(rooms=5, least=4):
    return sum(comb(rooms, k) for k in range(least, rooms + 1))


def check(rooms=5, least=4):
    people = [(r, s) for r in range(rooms) for s in 'MF']
    return sum(len({r for r, _ in g}) == rooms and sum(s == 'M' for _, s in g) >= least
               for g in combinations(people, rooms))
