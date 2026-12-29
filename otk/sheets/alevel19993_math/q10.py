"""ข้อ 10 — The two middle parts and one end all touch: 5·4·3, and the other end has 3 colours again: 180.

The drawn lines stop short of each other; they are read as meeting, which gives the 4 parts stated.
``check`` tries every colouring."""
from itertools import product

PARAMS = {'colours': 5}
ANSWER = 180
VARIANTS = [{'colours': 3}, {'colours': 4}, {'colours': 6}]


def solve(colours=5):
    return colours * (colours - 1) * (colours - 2) ** 2


def check(colours=5):
    touching = (('left', 'top'), ('left', 'bottom'), ('right', 'top'), ('right', 'bottom'), ('top', 'bottom'))
    parts = ('left', 'right', 'top', 'bottom')
    total = 0
    for c in product(range(colours), repeat=4):
        of = dict(zip(parts, c))
        total += all(of[a] != of[b] for a, b in touching)
    return total
