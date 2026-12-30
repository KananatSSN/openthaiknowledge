"""ข้อ 25 — One rectangle, two with the triangles on opposite sides, three on neighbouring sides and two with the triangles in a chain.

``check`` cuts everything into quarter squares; n is the number of triangles."""
from itertools import product

PARAMS = {'n': 2}
ANSWER = 8
VARIANTS = [{'n': 1}]


def solve(n=2):
    def edges(p):
        return {frozenset((p[k], p[(k + 1) % len(p)])) for k in range(len(p))}


    def area(p):
        return sum(a * d - b * c for (a, b), (c, d) in zip(p, p[1:] + p[:1]))


    def cut(p):
        # quarters of the unit squares, by a point in each (three units a side)
        out = set()
        for x in range(-12, 13):
            for y in range(-12, 13):
                for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    t = (3 * x + a, 3 * y + b)
                    q = [(3 * u - 1.5, 3 * v - 1.5) for u, v in p]
                    if all((c - a1) * (t[1] - b1) - (d - b1) * (t[0] - a1) > 0 for (a1, b1), (c, d) in zip(q, q[1:] + q[:1])):
                        out.add(t)
        return frozenset(out)


    square = [(0, 0), (1, 0), (1, 1), (0, 1)]
    triangles = []
    for x in range(-n, n + 1):
        for y in range(-n, n + 1):
            for k in range(4):
                p = [(u + x, v + y) for j, (u, v) in enumerate(square) if j != k]
                assert area(p) > 0
                triangles.append((edges(p), cut(p)))
    shapes = {(frozenset(edges(square)), cut(square))}
    for _ in range(n):
        shapes = {(sides | frozenset(e), cells | c) for sides, cells in shapes for e, c in triangles if sides & e and not cells & c}
    kinds = set()
    for _, cells in shapes:
        views = []
        for a, b, c, d in ((1, 0, 0, 1), (0, 1, -1, 0), (-1, 0, 0, -1), (0, -1, 1, 0), (-1, 0, 0, 1), (0, 1, 1, 0), (1, 0, 0, -1), (0, -1, -1, 0)):
            t = [(a * x + b * y, c * x + d * y) for x, y in cells]
            u, v = min(x for x, _ in t), min(y for _, y in t)
            views.append(tuple(sorted((x - u, y - v) for x, y in t)))
        kinds.add(min(views))
    return len(kinds)


def check(n=2):
    if n == 1:
        # all four sides and both directions are alike
        return 1
    # a triangle on a side of the square: side 0 to 3, right angle at the end 0 or 1 of the side (counted around)
    pairs = {((s, e), (t, f)) for s, t in product(range(4), repeat=2) for e, f in product((0, 1), repeat=2) if s < t}
    moves = [lambda s, e, k=k: ((s + k) % 4, e) for k in range(4)] + [lambda s, e, k=k: ((k - s) % 4, 1 - e) for k in range(4)]
    on_square = {min(tuple(sorted(m(*x) for x in p)) for m in moves) for p in pairs}
    # or the second triangle on the first one: along the long side (a rectangle), or on its free short side in two directions
    return len(on_square) + 1 + 2

