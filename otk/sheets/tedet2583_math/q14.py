"""ข้อ 14 — A plane meets each of the 6 faces in one side at most.

``check`` cuts the solid with many planes; f is the size of the top against the base."""
PARAMS = {'f': 0.5}
ANSWER = 6
VARIANTS = [{'f': 0}]


def solve(f=0.5):
    return 2 + 4 if f else 5


def check(f=0.5):
    P = [(x, y, 0.0) for x, y in ((1, 1), (-1, 1), (-1, -1), (1, -1))]
    P += [(f * x, f * y, 1.0) for x, y, _ in P]
    edges = [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)]
    best = 0
    for a in range(-6, 7):
        for b in range(-6, 7):
            for c in range(1, 9):
                for d in range(-8, 9):
                    v = [a * x + b * y + c * z + d + 0.037 for x, y, z in P]
                    best = max(best, sum(v[i] * v[j] < 0 for i, j in edges))
    return best

