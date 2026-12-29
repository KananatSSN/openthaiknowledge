"""ข้อ 62 — teachers in the middle room: C(6, 2) = 15; in the big room with one pupil: 6 · C(5, 2) = 60.

``check`` gives every person a room."""
from itertools import product
from math import factorial

PARAMS = {'rooms': (2, 3, 4)}
ANSWER = 75
VARIANTS = [{'rooms': (2, 2, 5)}, {'rooms': (3, 3, 3)}]


def solve(rooms=(2, 3, 4)):
    out = 0
    for i, size in enumerate(rooms):
        if size >= 3:
            rest = [n - 3 * (i == j) for j, n in enumerate(rooms)]
            out += factorial(6) // (factorial(rest[0]) * factorial(rest[1]) * factorial(rest[2]))
    return out


def check(rooms=(2, 3, 4)):
    good = 0
    for t in range(3):
        for p in product(range(3), repeat=6):
            good += tuple(p.count(k) + 3 * (k == t) for k in range(3)) == rooms
    return good
