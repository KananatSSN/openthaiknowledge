"""ข้อ 17 — Only a square can be folded into a triangle. The answer is the option number.

``check`` tries the folds and counts the outer corners; o lists the numbers of outer corners."""
from itertools import combinations

PARAMS = {'o': [4, 4, 5, 4, 3]}
ANSWER = 5
VARIANTS = [{'o': [4, 5, 4, 3, 4]}]


def solve(o=[4, 4, 5, 4, 3]):
    # one of the two parts is not a triangle, or it is half of the paper; in a rectangle that is no square the halves do not meet
    w, h = 17, 12
    assert w != h
    return o.index(3) + 1


def check(o=[4, 4, 5, 4, 3]):
    w, h = 17, 12
    border = [(x, y) for x in range(w + 1) for y in range(h + 1) if x in (0, w) or y in (0, h)]


    def corners(points):
        # number of corners of the convex hull; points in whole numbers
        points = sorted(set(points))
        hull = []
        for row in (points, points[::-1]):
            part = []
            for p in row:
                while len(part) > 1 and (part[-1][0] - part[-2][0]) * (p[1] - part[-2][1]) <= (part[-1][1] - part[-2][1]) * (p[0] - part[-2][0]):
                    part.pop()
                part.append(p)
            hull += part[:-1]
        return len(hull)


    seen = set()
    for a, b in combinations(border, 2):
        u, v = b[0] - a[0], b[1] - a[1]
        n = u * u + v * v
        points = [(n * a[0], n * a[1]), (n * b[0], n * b[1])]
        side = 0
        for x, y in ((0, 0), (w, 0), (w, h), (0, h)):
            t = u * (y - a[1]) - v * (x - a[0])
            side |= 1 if t > 0 else 2 if t < 0 else 0
            points.append((n * x + 2 * t * v, n * y - 2 * t * u) if t > 0 else (n * x, n * y))
        if side == 3:
            seen.add(corners(points))
    return next(k for k, c in enumerate(o, 1) if c not in seen)

