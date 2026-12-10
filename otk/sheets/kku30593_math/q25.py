"""ข้อ 25 — two adjacent faces painted the same, four distinct colours on the rest, counted up to rotations of the cube: only the
half-turn about the axis through the shared edge's midpoint keeps the pair, so 4!/2 = 12.

The answer is the count. ``solve`` uses the pair's stabiliser; ``check`` lists all colourings and the 24 rotations."""

PARAMS = {'colours': 4}
ANSWER = 12
VARIANTS = [{'colours': 5}, {'colours': 6}, {'colours': 7}]


def solve(colours=4):
    import math
    return math.perm(colours, 4) // 2


def check(colours=4):
    from itertools import permutations
    # faces 0 U, 1 D, 2 F, 3 B, 4 L, 5 R; generators: turn about the vertical axis and about the left-right axis
    turn_y = (0, 1, 5, 4, 2, 3)
    turn_x = (2, 3, 1, 0, 4, 5)
    rots = {tuple(range(6))}
    frontier = list(rots)
    while frontier:
        r = frontier.pop()
        for g in (turn_y, turn_x):
            s = tuple(r[g[i]] for i in range(6))
            if s not in rots:
                rots.add(s)
                frontier.append(s)
    seen = set()
    for cs in permutations(range(colours), 4):
        faces = ["G", None, "G", None, None, None]               # U and F share an edge
        rest = [1, 3, 4, 5]
        for f, c in zip(rest, cs):
            faces[f] = c
        seen.add(min(tuple(str(faces[r[i]]) for i in range(6)) for r in rots))
    return len(seen)
