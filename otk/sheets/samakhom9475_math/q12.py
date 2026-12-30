"""ข้อ 12 — 6 faces for the pair, 5 for the other three, C(5, 2) choices of dice: 300.

``check`` lists all throws; faces is the number of faces."""
from itertools import product

PARAMS = {'faces': 6}
ANSWER = 300
VARIANTS = [{'faces': 4}]


def solve(faces=6):
    return faces * (faces - 1) * 10


def check(faces=6):
    return sum(sorted(t.count(v) for v in set(t)) == [2, 3] for t in product(range(faces), repeat=5))
