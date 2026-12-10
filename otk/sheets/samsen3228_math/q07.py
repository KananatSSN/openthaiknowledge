"""ข้อ 7 — put D at the origin: A = (1, −1), B = (0, −2) and C = (2, 0). BD = CD = 2, AB = AC = AD = √2 and C, A, B lie on one line,
but AD = √2 ≠ BD = 2 (statement 2 is false).

The answer is the false statement. ``k`` scales the first step. ``solve`` uses compass vectors; ``check`` searches lattice points that
satisfy every bearing."""

PARAMS = {'k': 1}
ANSWER = 2
VARIANTS = [{'k': 2}, {'k': 3}, {'k': 5}]


def solve(k=1):
    import math
    D = (0, 0)
    A = (k, -k)
    B = (D[0], A[1] - k)               # south of D and south-west of A
    C = (A[0] + k, D[1])               # east of D and north-east of A
    d = math.dist
    col = (A[0] - C[0]) * (B[1] - C[1]) - (A[1] - C[1]) * (B[0] - C[0]) == 0
    sts = [d(B, D) == d(C, D), d(A, D) == d(B, D), abs(d(A, B) - d(A, C)) < 1e-12 and abs(d(A, C) - d(A, D)) < 1e-12, col]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)


def check(k=1):
    sw = lambda P, Q: P[0] - Q[0] == P[1] - Q[1] < 0          # P is south-west of Q
    se = lambda P, Q: P[0] - Q[0] == Q[1] - P[1] > 0
    ne = lambda P, Q: P[0] - Q[0] == P[1] - Q[1] > 0
    D, A = (0, 0), (k, -k)
    assert se(A, D)
    B = next((x, y) for x in range(-10 * k, 10 * k + 1) for y in range(-10 * k, 0) if sw((x, y), A) and x == D[0])
    C = next((x, y) for x in range(1, 10 * k + 1) for y in range(-10 * k, 10 * k + 1) if ne((x, y), A) and y == D[1])
    d2 = lambda P, Q: (P[0] - Q[0]) ** 2 + (P[1] - Q[1]) ** 2
    sts = [d2(B, D) == d2(C, D), d2(A, D) == d2(B, D), d2(A, B) == d2(A, C) == d2(A, D),
           (A[0] - C[0]) * (B[1] - C[1]) == (A[1] - C[1]) * (B[0] - C[0])]
    bad = [i + 1 for i, s in enumerate(sts) if not s]
    return bad[0] if len(bad) == 1 else tuple(bad)
