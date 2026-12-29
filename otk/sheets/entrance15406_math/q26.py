"""ข้อ 26 — 1 and 4 use 3 twice, 2 starts from {2, 3, 4}, and 3 has the value 1, which is not in B.

``check`` tests the options against all six such functions."""
from itertools import permutations

PARAMS = {'b': (2, 3, 4)}
ANSWER = '5'
VARIANTS = [{'b': (1, 2, 3)}]
_O = (((1, 3), (2, 4), (3, 3)), ((2, 2), (3, 3), (4, 1)), ((1, 1), (2, 2), (3, 3)), ((1, 2), (3, 3), (2, 3)))


def solve(b=(2, 3, 4)):
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if sorted(x for x, y in o) == [1, 2, 3] and sorted(y for x, y in o) == sorted(b)) or '5'


def check(b=(2, 3, 4)):
    good = [set(zip((1, 2, 3), p)) for p in permutations(b)]
    return ', '.join(str(i) for i, o in enumerate(_O, 1) if set(o) in good) or '5'
