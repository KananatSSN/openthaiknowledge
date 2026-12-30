"""ข้อ 27 — Each boat carries 15 kg: 7, 5 and 8.

``check`` tries the three missing weights; b lists the known boxes."""
from itertools import permutations

PARAMS = {'b': ((2, 6), (9, 1), (4, 3))}
ANSWER = 4
VARIANTS = [{'b': ((4, 3), (2, 6), (9, 1))}]


def solve(b=((2, 6), (9, 1), (4, 3))):
    x, y, z = (15 - sum(p) for p in b)
    return x + y - z


def check(b=((2, 6), (9, 1), (4, 3))):
    known = {v for p in b for v in p}
    for x, y, z in permutations(set(range(1, 10)) - known):
        if x + sum(b[0]) == y + sum(b[1]) == z + sum(b[2]):
            return x + y - z
    return None

