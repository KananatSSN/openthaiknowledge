"""ข้อ 3 — (3, 2) satisfies 2x − y = 4 and 6x + y = 20 (option 1).

The answer is the option whose two equations both hold at the point. ``check`` solves each system and compares."""

PARAMS = {'pt': (3, 2), 'options': (((2, -1, 4), (6, 1, 20)), ((2, 1, 4), (6, 1, 20)), ((2, 1, 4), (6, -1, 20)), ((2, 1, 4), (6, -1, -20)))}
ANSWER = 1
VARIANTS = [{'pt': (2, 0), 'options': (((2, 1, 4), (6, 1, 12)), ((2, -1, 4), (6, 1, 20)), ((2, 1, 4), (6, -1, 20)), ((2, 1, 4), (6, -1, -20)))}, {'options': (((2, 1, 4), (6, 1, 20)), ((2, 1, 4), (6, -1, 20)), ((2, -1, 4), (6, 1, 20)), ((2, 1, 4), (6, -1, -20)))}, {'pt': (1, -2), 'options': (((2, -1, 4), (6, 1, 4)), ((2, 1, 4), (6, 1, 20)), ((2, 1, 4), (6, -1, 20)), ((2, 1, 4), (6, -1, -20)))}]


def solve(pt=(3, 2), options=(((2, -1, 4), (6, 1, 20)), ((2, 1, 4), (6, 1, 20)), ((2, 1, 4), (6, -1, 20)), ((2, 1, 4), (6, -1, -20)))):
    x, y = pt
    hits = [k for k, s in enumerate(options, 1) if all(a * x + b * y == c for a, b, c in s)]
    assert len(hits) == 1
    return hits[0]


def check(pt=(3, 2), options=(((2, -1, 4), (6, 1, 20)), ((2, 1, 4), (6, 1, 20)), ((2, 1, 4), (6, -1, 20)), ((2, 1, 4), (6, -1, -20)))):
    import numpy as np
    hits = []
    for k, s in enumerate(options, 1):
        A = np.array([[s[0][0], s[0][1]], [s[1][0], s[1][1]]], dtype=float)
        if abs(np.linalg.det(A)) < 1e-12:
            continue
        sol = np.linalg.solve(A, np.array([s[0][2], s[1][2]], dtype=float))
        if abs(sol[0] - pt[0]) < 1e-9 and abs(sol[1] - pt[1]) < 1e-9:
            hits.append(k)
    return hits[0] if len(hits) == 1 else None
