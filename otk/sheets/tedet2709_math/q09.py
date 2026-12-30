"""ข้อ 9 — Seven cubes in front and one behind, glued to the middle column in the second layer.

``check`` tests which of the possible cubes can be left out; f lists the heights seen from the front."""
from itertools import combinations

PARAMS = {'f': (3, 2, 2)}
ANSWER = 8
VARIANTS = [{'f': (2, 2, 2)}]


def joined(s):
    left = set(s)
    todo = [left.pop()]
    while todo:
        c = todo.pop()
        for d in list(left):
            if sum(abs(a - b) for a, b in zip(c, d)) == 1:
                left.remove(d)
                todo.append(d)
    return not left


def solve(f=(3, 2, 2)):
    top = {(0, 0), (1, 0), (2, 0), (1, 1)}               # column from the left, row from the front
    side = {(0, z) for z in range(1, max(f) + 1)} | {(1, 2)}
    front = {(x, z) for x in range(3) for z in range(1, f[x] + 1)}
    may = [(x, y, z) for x, y in top for z in range(1, 4) if (x, z) in front and (y, z) in side]
    sizes = set()
    for n in range(1, len(may) + 1):
        for s in combinations(may, n):
            if {c[:2] for c in s} == top and {c[1:] for c in s} == side and {(c[0], c[2]) for c in s} == front and joined(s):
                sizes.add(n)
    return sizes.pop() if len(sizes) == 1 else None


def check(f=(3, 2, 2)):
    body = {(x, 0, z) for x in range(3) for z in range(1, f[x] + 1)}      # nothing else can show these squares
    behind = {(1, 1, 2)}                      # the only cube of the back row
    body |= {(1, 0, 2)}                       # the only cube it can be glued to
    return len(body | behind)

