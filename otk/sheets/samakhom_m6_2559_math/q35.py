"""ข้อ 35 — AB − BA has trace 0, so its square is −det(AB − BA)·I, which commutes with every C: any matrix will do.

``e`` is the power 2. ``check`` tests the four matrices with a single 1 against many A and B."""
from itertools import product

PARAMS = {'e': 2}
ANSWER = 'ทุกเมทริกซ์'
VARIANTS = [{'e': 1}, {'e': 3}, {'e': 4}]


def solve(e):
    return 'ทุกเมทริกซ์' if e % 2 == 0 else 'เฉพาะ kI'


def check(e):
    mul = lambda P, Q: (P[0] * Q[0] + P[1] * Q[2], P[0] * Q[1] + P[1] * Q[3], P[2] * Q[0] + P[3] * Q[2], P[2] * Q[1] + P[3] * Q[3])
    M = list(product((-1, 0, 2), repeat=4))
    powers = set()
    for A in M[::4]:
        for B in M[::5]:
            D = tuple(p - q for p, q in zip(mul(A, B), mul(B, A)))
            P = D
            for _ in range(e - 1):
                P = mul(P, D)
            powers.add(P)
    units = [tuple(int(i == j) for j in range(4)) for i in range(4)]
    free = [all(mul(P, C) == mul(C, P) for P in powers) for C in units]
    return 'ทุกเมทริกซ์' if all(free) else 'เฉพาะ kI' if not any(free) else None
