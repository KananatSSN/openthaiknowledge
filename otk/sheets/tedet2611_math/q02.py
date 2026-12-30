"""ข้อ 2 — Three steps to the right and three up.

``check`` walks over the drawn lines; u is the 3 steps up."""
PARAMS = {'u': 3}
ANSWER = 600
VARIANTS = [{'u': 5}]


def solve(u=3):
    return 100 * (3 + u)


def check(u=3):
    roads = [[(x, 0) for x in range(4)] + [(3, y) for y in range(1, u + 1)], [(2, 0), (2, -1), (2, -2)], [(0, 0), (0, 1), (0, 2)] + [(-x, 2) for x in range(1, 5)]]
    edges = {frozenset(e) for w in roads for e in zip(w, w[1:])}
    at, steps = {(0, 0)}, 0
    while (3, u) not in at:
        at |= {p for e in edges if e & at for p in e}
        steps += 1
    return 100 * steps

