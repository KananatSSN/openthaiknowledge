"""ข้อ 13 — Picture 5. The answer is the option number.

``check`` compares with the eleven nets by the way the rows overlap; o lists the squares of each picture."""
PARAMS = {'o': [[(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)], [(0, 0), (0, 1), (0, 2), (1, 2), (1, 3), (1, 4)], [(0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0)], [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)], [(0, 1), (1, 0), (1, 1), (1, 2), (2, 2), (3, 2)]]}
ANSWER = 5
VARIANTS = [{'o': [[(0, 0), (0, 1), (0, 2), (1, 2), (1, 3), (1, 4)], [(0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0)], [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)], [(0, 1), (1, 0), (1, 1), (1, 2), (2, 2), (3, 2)], [(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)]]}]


def solve(o=[[(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)], [(0, 0), (0, 1), (0, 2), (1, 2), (1, 3), (1, 4)], [(0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0)], [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)], [(0, 1), (1, 0), (1, 1), (1, 2), (2, 2), (3, 2)]]):
    def folds(cells):
        cells = set(map(tuple, cells))
        # roll a cube over the squares: down, north, south, west, east
        start = min(cells)
        face, todo = {start: (0, 1, 2, 3, 4)}, [start]
        turn = {(-1, 0): lambda d, n, s, w, e: (n, 5 - d, d, w, e), (1, 0): lambda d, n, s, w, e: (s, d, 5 - d, w, e),
                (0, -1): lambda d, n, s, w, e: (w, n, s, 5 - d, d), (0, 1): lambda d, n, s, w, e: (e, n, s, d, 5 - d)}
        # opposite faces add up to 5
        face[start] = (0, 1, 4, 2, 3)
        while todo:
            r, c = todo.pop()
            for (a, b), f in turn.items():
                p = (r + a, c + b)
                if p in cells and p not in face:
                    face[p] = f(*face[(r, c)])
                    todo.append(p)
        return len({f[0] for f in face.values()}) == 6


    return next(k for k, c in enumerate(o, 1) if not folds(c))


def check(o=[[(1, 0), (1, 1), (1, 2), (1, 3), (0, 2), (2, 2)], [(0, 0), (0, 1), (0, 2), (1, 2), (1, 3), (1, 4)], [(0, 2), (1, 2), (1, 1), (2, 1), (2, 0), (3, 0)], [(0, 0), (0, 1), (1, 1), (2, 1), (3, 1), (3, 2)], [(0, 1), (1, 0), (1, 1), (1, 2), (2, 2), (3, 2)]]):
    def shape(cells):
        out = []
        for f in (lambda r, c: (r, c), lambda r, c: (c, r)):
            for a in (1, -1):
                for b in (1, -1):
                    p = [(a * x, b * y) for x, y in (f(*q) for q in cells)]
                    x0, y0 = min(x for x, _ in p), min(y for _, y in p)
                    out.append(tuple(sorted((x - x0, y - y0) for x, y in p)))
        return min(out)


    nets = {shape([(1, j) for j in range(4)] + [(0, a), (2, b)]) for a in range(4) for b in range(4)}
    nets |= {shape([(1, 0), (1, 1), (1, 2), (2, 2), (2, 3), (0, b)]) for b in range(3)}
    nets |= {shape([(0, 0), (0, 1), (1, 1), (1, 2), (2, 2), (2, 3)]), shape([(0, 0), (0, 1), (0, 2), (1, 2), (1, 3), (1, 4)])}
    assert len(nets) == 11
    return next(k for k, c in enumerate(o, 1) if shape(c) not in nets)

