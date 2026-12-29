"""ข้อ 3 — 1 shades (A ∩ B) − C; 2 is A ∩ B′ on both sides; 3 gives {−2, −3}; the union in 4 is A itself.

``check`` tests the regions and the sets."""
from itertools import product

PARAMS = {'claim': (-1, 0, 1, 2, 3)}            # the set in statement 4
ANSWER = '(2), (3)'
VARIANTS = [{'claim': (1, 2, 3)}]


def solve(claim=(-1, 0, 1, 2, 3)):
    return '(2), (3), (4)' if set(claim) == {1, 2, 3} else '(2), (3)'


def check(claim=(-1, 0, 1, 2, 3)):
    regions = [(a, b, c) for a, b, c in product((True, False), repeat=3) if a or not c]    # C lies in A
    one = all((a and b and not c) == (c and not (a and b)) for a, b, c in regions)
    two = all((a and not (a and b)) == ((not b) and not (not a)) for a, b in product((True, False), repeat=2))
    U = set(range(-4, 5))
    A, B = {1, 2, 3}, {x for x in U if x * x - 1 <= 0}
    C = {-x for x in A}
    t = (one, two, (A | (U - B)) & C == {-2, -3}, (A & B) | (A & (U - B)) == set(claim))
    return ', '.join(f'({i})' for i, v in enumerate(t, 1) if v)
