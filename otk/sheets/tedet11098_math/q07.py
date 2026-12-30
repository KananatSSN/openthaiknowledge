"""ข้อ 7 — P = 2 − √2 and Q = 3 + √2. The answer is the option number.

``check`` swings the diagonals down; o lists the options as (whole part of P, sign of √2 in P, whole part of Q, sign of √2 in Q)."""
from math import sqrt

PARAMS = {'o': ((0, 1, 4, 1), (0, 1, 5, -1), (1, -1, 4, 1), (2, -1, 3, 1), (3, -1, 2, 1))}
ANSWER = 4
VARIANTS = [{'o': ((2, -1, 3, 1), (0, 1, 5, -1), (1, -1, 4, 1), (0, 1, 4, 1), (3, -1, 2, 1))}]


def solve(o=((0, 1, 4, 1), (0, 1, 5, -1), (1, -1, 4, 1), (2, -1, 3, 1), (3, -1, 2, 1))):
    return o.index((2, -1, 3, 1)) + 1


def check(o=((0, 1, 4, 1), (0, 1, 5, -1), (1, -1, 4, 1), (2, -1, 3, 1), (3, -1, 2, 1))):
    B, C, D, A = 2, 3, 3 + 1j, 2 + 1j
    P, Q = B - abs(D - B), C + abs(A - C)
    ok = [k for k, (a, s, b, t) in enumerate(o, 1) if abs(a + s * sqrt(2) - P) < 1e-9 and abs(b + t * sqrt(2) - Q) < 1e-9]
    return ok[0] if len(ok) == 1 else None

