"""ข้อ 9 — Counts the cubes on the edges of the stack.

``check`` counts the free faces of every cube from the heights; f is the height 2 of the low part in front."""
PARAMS = {'f': 2}
ANSWER = 51
VARIANTS = [{'f': 3}]


def solve(f=2):
    tops = {(x, y): 6 if x < 2 else (4 if y >= 3 else f) for x in range(6) for y in range(6)}
    cubes = {(x, y, z) for (x, y), t in tops.items() for z in range(t)}
    sides = ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1))
    return sum(sum((x + a, y + b, z + c) not in cubes for a, b, c in sides) == 2 for x, y, z in cubes)


def check(f=2):
    tops = {(x, y): 6 if x < 2 else (4 if y >= 3 else f) for x in range(6) for y in range(6)}
    n = 0
    for (x, y), t in tops.items():
        near = [tops.get(p, 0) for p in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1))]
        for z in range(t):
            free = (z == 0) + (z == t - 1) + sum(z >= m for m in near)
            n += free == 2
    return n

