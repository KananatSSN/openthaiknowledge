"""ข้อ 27 — 180 horizontal and vertical segments, plus 3-4-5 segments: (6 − 3)(6 − 4) positions × 2 slopes × 2 orientations = 24: 204.

The answer is the count on an n × n lattice (coordinates 0 to n − 1). ``check`` tries every pair of points."""

PARAMS = {'n': 6}
ANSWER = 204
VARIANTS = [{'n': 4}, {'n': 8}, {'n': 11}]


def solve(n=6):
    import math
    tot = 0
    for dx in range(n):
        for dy in range(n):
            if (dx, dy) == (0, 0):
                continue
            d2 = dx * dx + dy * dy
            if math.isqrt(d2) ** 2 == d2:
                ways = (n - dx) * (n - dy)
                tot += ways * (2 if dx and dy else 1)
    return tot


def check(n=6):
    import math
    from itertools import combinations
    pts = [(x, y) for x in range(n) for y in range(n)]
    cnt = 0
    for P, Q in combinations(pts, 2):
        d2 = (P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2
        cnt += math.isqrt(d2) ** 2 == d2
    return cnt
