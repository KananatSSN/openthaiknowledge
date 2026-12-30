"""ข้อ 7 — 5, 4, 4, 4 and 4 centres. The answer is the option number.

``check`` compares the pictures in pairs; o lists the centres of the arcs of each picture."""
PARAMS = {'o': [[(0, 0), (0, 2), (2, 0), (0, -2), (-2, 0)], [(0, 1), (1, 0), (0, -1), (-1, 0)], [(2, 2), (2, -2), (-2, 2), (-2, -2)], [(0, 0), (1, 0), (2, 0), (3, 0)], [(0, 2), (0, -2), (1, 0), (-1, 0)]]}
ANSWER = 1
VARIANTS = [{'o': [[(0, 1), (1, 0), (0, -1), (-1, 0)], [(2, 2), (2, -2), (-2, 2), (-2, -2)], [(0, 0), (1, 0), (2, 0), (3, 0)], [(0, 2), (0, -2), (1, 0), (-1, 0)], [(0, 0), (0, 2), (2, 0), (0, -2), (-2, 0)]]}]


def solve(o=[[(0, 0), (0, 2), (2, 0), (0, -2), (-2, 0)], [(0, 1), (1, 0), (0, -1), (-1, 0)], [(2, 2), (2, -2), (-2, 2), (-2, -2)], [(0, 0), (1, 0), (2, 0), (3, 0)], [(0, 2), (0, -2), (1, 0), (-1, 0)]]):
    n = [len(set(map(tuple, c))) for c in o]
    return n.index(max(n)) + 1


def check(o=[[(0, 0), (0, 2), (2, 0), (0, -2), (-2, 0)], [(0, 1), (1, 0), (0, -1), (-1, 0)], [(2, 2), (2, -2), (-2, 2), (-2, -2)], [(0, 0), (1, 0), (2, 0), (3, 0)], [(0, 2), (0, -2), (1, 0), (-1, 0)]]):
    def centres(c):
        return sum(all(c[j] != c[i] for j in range(i)) for i in range(len(c)))


    return next(k for k, c in enumerate(o, 1) if all(centres(c) > centres(e) for e in o if e is not c))

