"""ข้อ 29 — C(5, 1) reflected back in the x-axis is B(5, −1), so the shift is B − A = (7, −4) = Q − P and P = (4 − 7, −1 + 4) = (−3, 3).

The answer is P. ``check`` searches integer points P."""

PARAMS = {'Q': (4, -1), 'A': (-2, 3), 'C': (5, 1)}
ANSWER = (-3, 3)
VARIANTS = [{'Q': (0, 0)}, {'C': (1, -2)}, {'A': (3, 3), 'Q': (2, 5)}]


def solve(Q=(4, -1), A=(-2, 3), C=(5, 1)):
    B = (C[0], -C[1])
    v = (B[0] - A[0], B[1] - A[1])
    return Q[0] - v[0], Q[1] - v[1]


def check(Q=(4, -1), A=(-2, 3), C=(5, 1)):
    for px in range(-50, 51):
        for py in range(-50, 51):
            v = (Q[0] - px, Q[1] - py)
            B = (A[0] + v[0], A[1] + v[1])
            if (B[0], -B[1]) == C:
                return px, py
    return None
