"""ข้อ 22 — The T-shape always covers three squares of one colour and one of the other, and six of them cannot balance twelve and twelve in this board. The answer is the option number.

``check`` fills the board from the last square backwards; o lists the squares of the pieces."""
from itertools import product

PARAMS = {'o': [[[0, 0], [0, 1], [1, 1]], [[0, 0], [0, 1], [1, 0], [1, 1]], [[0, 0], [1, 0], [2, 0], [1, 1]], [[0, 0], [1, 0], [2, 0], [2, 1]], [[0, 0], [1, 0], [2, 0], [3, 0]]]}
ANSWER = 3
VARIANTS = [{'o': [[[0, 0], [0, 1], [1, 0], [1, 1]], [[0, 0], [1, 0], [2, 0], [1, 1]], [[0, 0], [1, 0], [2, 0], [2, 1]], [[0, 0], [1, 0], [2, 0], [3, 0]], [[0, 0], [0, 1], [1, 1]]]}]


def solve(o=[[[0, 0], [0, 1], [1, 1]], [[0, 0], [0, 1], [1, 0], [1, 1]], [[0, 0], [1, 0], [2, 0], [1, 1]], [[0, 0], [1, 0], [2, 0], [2, 1]], [[0, 0], [1, 0], [2, 0], [3, 0]]]):
    def fits(piece):
        turned = []
        for m in (1, -1):
            t = [(r, m * c) for r, c in piece]
            for _ in range(4):
                t = [(c, -r) for r, c in t]
                r0, c0 = min(t)
                turned.append([(r - r0, c - c0) for r, c in t])
        def fill(free):
            if not free:
                return True
            r, c = min(free)
            sets = [{(r + a, c + b) for a, b in t} for t in turned]
            return any(s <= free and fill(free - s) for s in sets)
        return fill({(r, c) for r in range(4) for c in range(6)})
    return next(k for k, p in enumerate(o, 1) if not fits(p))


def check(o=[[[0, 0], [0, 1], [1, 1]], [[0, 0], [0, 1], [1, 0], [1, 1]], [[0, 0], [1, 0], [2, 0], [1, 1]], [[0, 0], [1, 0], [2, 0], [2, 1]], [[0, 0], [1, 0], [2, 0], [3, 0]]]):
    board = [(r, c) for r in range(4) for c in range(6)]
    def can(piece):
        places = set()
        for r0, c0 in board:
            for s, t, swap in product((1, -1), (1, -1), (0, 1)):
                q = [(r0 + s * p[swap], c0 + t * p[1 - swap]) for p in piece]
                if all(x in board for x in q):
                    places.add(sum(2 ** board.index(x) for x in q))
        seen = {0}
        for k in range(23, -1, -1):
            here = [m for m in places if m >> k == 1]
            seen = {s | m for s in seen if not s >> k & 1 for m in here if not s & m} | {s for s in seen if s >> k & 1}
        return bool(seen)
    bad = [k for k, p in enumerate(o, 1) if not can(p)]
    return bad[0] if len(bad) == 1 else None

