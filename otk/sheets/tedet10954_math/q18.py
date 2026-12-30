"""ข้อ 18 — The points of the star are the corners of the paper. The answer is the option number.

``check`` unfolds each cut; o lists two points of each cut, the folded triangle having its right angle at the origin, the middle of the paper at (0, 2) and the corner of the paper at (2, 0)."""
PARAMS = {'o': [[[1, 0], [1, 2]], [[0, 0], [1, 1]], [[0, 2], [1, 0]], [[2, 0], [0, 1]], [[0, 1], [1, 0]]]}
ANSWER = 4
VARIANTS = [{'o': [[[0, 0], [1, 1]], [[0, 2], [1, 0]], [[2, 0], [0, 1]], [[0, 1], [1, 0]], [[1, 0], [1, 2]]]}]


def solve(o=[[[1, 0], [1, 2]], [[0, 0], [1, 1]], [[0, 2], [1, 0]], [[2, 0], [0, 1]], [[0, 1], [1, 0]]]):
    return next(k for k, c in enumerate(o, 1) if [2, 0] in c and any(x == 0 and 0 < y < 2 for x, y in c))


def check(o=[[[1, 0], [1, 2]], [[0, 0], [1, 1]], [[0, 2], [1, 0]], [[2, 0], [0, 1]], [[0, 1], [1, 0]]]):
    for k, c in enumerate(o, 1):
        pts = set()
        for x, y in c:
            u, v = x, 2 - y
            pts |= {(s * p, t * w) for p, w in ((u, v), (v, u)) for s in (1, -1) for t in (1, -1)}
        tips = {p for p in pts if abs(p[0]) == abs(p[1])}
        dents = pts - tips
        if tips == {(2, 2), (2, -2), (-2, 2), (-2, -2)} and len(dents) == 4 and all(0 in p and 0 < max(map(abs, p)) < 2 for p in dents):
            return k
    return None

