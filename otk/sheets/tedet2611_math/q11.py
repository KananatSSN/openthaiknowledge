"""ข้อ 11 — 6 + 6 + 3 + 9.

``check`` finds the areas from the corners; b is the lower edge 4 of the trapezoid."""
PARAMS = {'b': 4}
ANSWER = 24
VARIANTS = [{'b': 6}]


def solve(b=4):
    return (3 + 2 + 1) + 3 * 2 + 2 * 3 // 2 + (2 + b) * 3 // 2


def check(b=4):
    def twice(p):
        return abs(sum(a[0] * c[1] - a[1] * c[0] for a, c in zip(p, p[1:] + p[:1])))
    shapes = [[(0, 0), (3, 0), (3, 1), (2, 1), (2, 2), (1, 2), (1, 3), (0, 3)], [(6, 0), (9, 0), (7, 2), (4, 2)], [(3, 3), (4, 6), (2, 6)], [(6, 3), (8, 3), (5 + b, 6), (5, 6)]]
    total = sum(map(twice, shapes))
    return total // 2 if total % 2 == 0 else None

