"""ข้อ 2.2 — cubes painted with exactly 4 of k = 5 colours, touching faces different, counted up to rotation: with 4 colours on 6 faces two
opposite pairs share colours and the third pair takes the other two, one cube per choice of the doubled pair: C(k, 4)·C(4, 2) = 30.

The answer is the count. ``check`` lists all proper colourings and counts orbits under the 24 rotations.
"""

from itertools import product
from math import comb

PARAMS = {"k": 5}
ANSWER = 30
VARIANTS = [{"k": 4}, {"k": 6}, {"k": 7}]
NOTE = "'ใช้แค่ 4 สี' is read as exactly four colours used (at most four would add the 3-colour cubes: 40 for k = 5)."

# faces: 0 up, 1 down, 2 front, 3 back, 4 left, 5 right
OPP = {0: 1, 1: 0, 2: 3, 3: 2, 4: 5, 5: 4}


def solve(k=5):
    return comb(k, 4) * comb(4, 2)


def _rotations():
    turn_v = (0, 1, 4, 5, 3, 2)          # about the up–down axis: front→left→back→right
    turn_h = (2, 3, 1, 0, 4, 5)          # about the left–right axis: up→front→down→back
    group, frontier = {tuple(range(6))}, [tuple(range(6))]
    while frontier:
        g = frontier.pop()
        for t in (turn_v, turn_h):
            h = tuple(g[t[i]] for i in range(6))
            if h not in group:
                group.add(h)
                frontier.append(h)
    return group


def check(k=5):
    rots = _rotations()
    seen = set()
    for c in product(range(k), repeat=6):
        if len(set(c)) != 4 or any(c[a] == c[b] for a in range(6) for b in range(6) if a < b and OPP[a] != b):
            continue
        seen.add(min(tuple(c[r[i]] for i in range(6)) for r in rots))
    return len(seen) if len(rots) == 24 else None
