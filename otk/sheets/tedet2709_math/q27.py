"""ข้อ 27 — There are eight figures, three triangles and five with four corners; three of them are shown.

``check`` glues two triangles of half a square; w is the number of peg columns."""
from itertools import combinations, permutations, product

PARAMS = {'w': 3}
ANSWER = 5
VARIANTS = [{'w': 2}]


SHOWN = (((0, 2), (2, 2), (1, 1)), ((0, 1), (1, 1), (1, 2), (2, 0)), ((0, 2), (1, 1), (1, 0), (0, 1)))


def turn(a, b, c):
    return (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])


def simple(p):
    """No straight corner, no crossing and no touching sides."""
    n = len(p)
    if any(turn(p[i - 2], p[i - 1], p[i]) == 0 for i in range(n)):
        return False
    if n == 3:
        return True
    for a, b, c, d in (p, p[1:] + p[:1]):          # the two pairs of opposite sides
        if turn(a, b, c) * turn(a, b, d) <= 0 and turn(c, d, a) * turn(c, d, b) <= 0:
            return False
    return True


def form(sides):
    """The same figure turned, mirrored or moved gives the same value."""
    every = []
    for k in range(8):
        s = [[(-x if k & 1 else x, -y if k & 2 else y) for x, y in side] for side in sides]
        s = [[(y, x) if k & 4 else (x, y) for x, y in side] for side in s]
        left, low = min(x for side in s for x, _ in side), min(y for side in s for _, y in side)
        every.append(tuple(sorted(tuple(sorted((x - left, y - low) for x, y in side)) for side in s)))
    return min(every)


def solve(w=3):
    pegs = list(product(range(w), range(3)))
    found = set()
    for n in (3, 4):                          # area 1 without a peg inside leaves four pegs on the edge
        for p in permutations(pegs, n):
            if p[0] == min(p) and abs(sum(p[i - 1][0] * p[i][1] - p[i][0] * p[i - 1][1] for i in range(n))) == 2 and simple(p):
                found.add(form([(p[i - 1], p[i]) for i in range(n)]))
    return len(found - {form([(p[i - 1], p[i]) for i in range(len(p))]) for p in SHOWN})


def check(w=3):
    pegs = list(product(range(w), range(3)))
    half = [t for t in combinations(pegs, 3) if abs(turn(*t)) == 1]
    found = set()
    for s, t in combinations(half, 2):
        common = set(s) & set(t)
        if len(common) == 2:
            a, b = common
            c, d = (set(s) - common).pop(), (set(t) - common).pop()
            if turn(a, b, c) * turn(a, b, d) < 0:
                ring = [a, c, b, d]
                ring = [p for i, p in enumerate(ring) if turn(ring[i - 1], p, ring[(i + 1) % 4]) != 0]
                found.add(form([(ring[i - 1], ring[i]) for i in range(len(ring))]))
    shown = {form([(p[i - 1], p[i]) for i in range(len(p))]) for p in SHOWN}
    return len([x for x in found if x not in shown])

