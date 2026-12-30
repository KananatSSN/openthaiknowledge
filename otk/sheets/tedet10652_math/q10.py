"""ข้อ 10 — The bar, the square, L, S and T.

``check`` grows the shapes; n is the number of sheets."""
from itertools import combinations, product

PARAMS = {'n': 4}
ANSWER = 5
VARIANTS = [{'n': 3}]


def solve(n=4):
    def least(s):
        views = []
        for a, b, c, d in ((1, 0, 0, 1), (0, 1, -1, 0), (-1, 0, 0, -1), (0, -1, 1, 0), (-1, 0, 0, 1), (0, 1, 1, 0), (1, 0, 0, -1), (0, -1, -1, 0)):
            t = [(a * x + b * y, c * x + d * y) for x, y in s]
            u, v = min(x for x, _ in t), min(y for _, y in t)
            views.append(tuple(sorted((x - u, y - v) for x, y in t)))
        return min(views)


    shapes = {((0, 0),)}
    for _ in range(n - 1):
        shapes = {least([*s, (x + a, y + b)]) for s in shapes for x, y in s for a, b in ((1, 0), (-1, 0), (0, 1), (0, -1)) if (x + a, y + b) not in s}
    return len(shapes)


def check(n=4):
    # all choices of boxes in a square; joined ones are told apart by their distances
    kinds = set()
    for s in combinations(list(product(range(n), repeat=2)), n):
        seen, todo = set(), [s[0]]
        while todo:
            x, y = todo.pop()
            if (x, y) in s and (x, y) not in seen:
                seen.add((x, y))
                todo += [(x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)]
        if len(seen) == n:
            kinds.add(tuple(sorted((a - c) ** 2 + (b - d) ** 2 for (a, b), (c, d) in combinations(s, 2))))
    return len(kinds)

