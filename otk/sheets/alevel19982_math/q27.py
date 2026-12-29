"""ข้อ 27 — Part 1 touches the other three, and 3 touches 2 and 4: 6·5·4·4 = 480 colourings.

``check`` tries every colouring."""
from itertools import product

PARAMS = {'colours': 6}
ANSWER = 480
VARIANTS = [{'colours': 3}, {'colours': 4}, {'colours': 5}]


def solve(colours=6):
    return colours * (colours - 1) * (colours - 2) ** 2


def check(colours=6):
    borders = ((0, 1), (0, 2), (0, 3), (1, 2), (2, 3))
    return sum(all(c[i] != c[j] for i, j in borders) for c in product(range(colours), repeat=4))
