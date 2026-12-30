"""ข้อ 18 — 4.3 − 0.6 − 0.7, 2.0 + 0.3 + 0.7, 4.3 − 2.0 + 0.7 and 2.0 + 0.6 + 0.7 − 0.3.

``check`` goes through the choices of cards; r is the result in tenths."""
from itertools import combinations, product

PARAMS = {'r': 30}
ANSWER = 4
VARIANTS = [{'r': 23}]


def solve(r=30):
    cards = (3, 6, 7, 20, 43)
    found = set()
    for signs in product((-1, 0, 1), repeat=5):
        if sum(a * b for a, b in zip(signs, cards)) == r:
            found.add(tuple(map(abs, signs)))
    return len(found)


def check(r=30):
    count = 0
    for n in range(1, 6):
        for c in combinations((3, 6, 7, 20, 43), n):
            less = sum(c) - r                 # twice the sum of the cards with minus
            count += less >= 0 and less % 2 == 0 and any(2 * sum(x) == less for k in range(n + 1) for x in combinations(c, k))
    return count

