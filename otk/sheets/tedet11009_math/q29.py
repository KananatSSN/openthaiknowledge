"""ข้อ 29 — A: 7 to E and 2 to G; B: 3 to F and 3 to D; C: 2 to D and 6 to G.

``check`` tests all ways to move the cars; c is the price from C to G."""
from itertools import product

PARAMS = {'c': 5}
ANSWER = 79
VARIANTS = [{'c': 6}]


def solve(c=5):
    # A gives g cars to G and 9 - g to E (at most 7), B fills F, and C takes the rest
    return min(4 * g + 2 * (9 - g) + 9 + 4 * 3 + 3 * 2 + 4 * (g - 2) + c * (8 - g) for g in range(2, 9))


def check(c=5):
    cost, room = ((6, 2, 5, 4), (4, 5, 3, 8), (3, 4, 7, c)), (5, 7, 3, 8)
    best = 10 ** 9
    for a in product(*(range(min(9, r) + 1) for r in room)):
        if sum(a) != 9:
            continue
        rest = [r - x for r, x in zip(room, a)]
        for b in product(*(range(min(6, r) + 1) for r in rest)):
            if sum(b) == 6:
                d = [r - x for r, x in zip(rest, b)]
                best = min(best, sum(p * n for row, ns in zip(cost, (a, b, d)) for p, n in zip(row, ns)))
    return best

