"""ข้อ 30 — Fon has 47, Kate 63, Phrae 74 and Chali 12.

``check`` assigns the four numbers in every way; c is the 63 guessed for Kate and Phrae."""
from itertools import permutations

PARAMS = {'c': 63}
ANSWER = 110
VARIANTS = [{'c': 55}]


def solve(c=63):
    return 47 + c


def check(c=63):
    out = set()
    for chali, fon, kate, phrae in permutations((74, 47, c, 12)):
        right = ((chali == 74) + (fon == 47), (kate == c) + (fon == 74), (phrae == 74) + (kate == 47), (phrae == c) + (chali == 12))
        if right == (1, 1, 1, 1):
            out.add(fon + kate)
    return out.pop() if len(out) == 1 else None
