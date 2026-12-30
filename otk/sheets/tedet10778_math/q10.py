"""ข้อ 10 — 2 ways to B and 3! from B to C.

``check`` counts the paths along the edges; c is the corner C."""
from itertools import product
from math import factorial

PARAMS = {'c': (2, 1, 2)}
ANSWER = 12
VARIANTS = [{'c': (2, 0, 2)}]


def solve(c=(2, 1, 2)):
    x, y, z = c
    return 2 * factorial(x - 1 + y + z - 1)


def check(c=(2, 1, 2)):
    cubes = ((0, 0, 0), (1, 0, 0), (1, 0, 1))
    edges = set()
    for cube in cubes:
        corners = [tuple(a + b for a, b in zip(cube, d)) for d in product((0, 1), repeat=3)]
        edges |= {(p, q) for p in corners for q in corners if sum(abs(a - b) for a, b in zip(p, q)) == 1}
    def ways(p, q):
        front = {p: 1}
        seen = {p}
        while q not in front:
            new = {}
            for a, n in front.items():
                for s, t in edges:
                    if s == a and t not in seen:
                        new[t] = new.get(t, 0) + n
            front = new
            seen |= set(new)
        return front[q]
    return ways((0, 0, 0), (1, 0, 1)) * ways((1, 0, 1), c)

