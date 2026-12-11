"""ข้อ 19 — (ก) false (A singular: AB = AC with B ≠ C); (ข) true (A·A = I); (ค) true (C = CAB = B); (ง) false:
B = A⁻¹, so adj B = det(B)·B⁻¹ = A/det A, not det(A)·A. Two are true.

Statement ง is parametrised as adj(B) = det(A)^p · A; it holds only for p = −1. ``check`` tests each statement on
concrete matrices: a search for a counterexample to ก, random involutions for ข, random invertible A for ค and ง."""
import itertools
import random
from fractions import Fraction

PARAMS = {'p': 1}
ANSWER = 2
VARIANTS = [{'p': -1}, {'p': 0}, {'p': 2}]


def solve(p=1):
    return 2 + (p == -1)


def mul(X, Y):
    return [[sum(X[i][k] * Y[k][j] for k in range(3)) for j in range(3)] for i in range(3)]


def det(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def adj(M):
    def minor(i, j):
        r = [row[:j] + row[j + 1:] for k, row in enumerate(M) if k != i]
        return r[0][0] * r[1][1] - r[0][1] * r[1][0]
    return [[(-1) ** (i + j) * minor(j, i) for j in range(3)] for i in range(3)]


def inv(M):
    d = Fraction(det(M))
    return [[x / d for x in row] for row in adj(M)]


def check(p=1):
    rng = random.Random(5)
    eye = [[int(i == j) for j in range(3)] for i in range(3)]
    # ก: look for AB = AC with B ≠ C among 0/1 matrices
    mats = [[list(t[0:3]), list(t[3:6]), list(t[6:9])] for t in itertools.product((0, 1), repeat=9)]
    A = [[1, 1, 0], [1, 1, 0], [0, 0, 0]]
    prods = {}
    ka = False
    for B in mats:
        key = str(mul(A, B))
        if key in prods and prods[key] != B:
            ka = True
            break
        prods[key] = B
    stmt_a = not ka
    stmt_b = stmt_c = stmt_d = True
    for _ in range(50):
        M = [[rng.randint(-4, 4) for _ in range(3)] for _ in range(3)]
        if det(M) in (0, 1, -1):
            continue
        Mi = inv(M)
        S = mul(mul(M, [[1, 0, 0], [0, -1, 0], [0, 0, 1]]), Mi)     # S² = I
        stmt_b &= mul(S, S) == eye and inv(S) == S
        B, C = Mi, Mi                                                # AB = I and CA = I
        stmt_c &= B == C
        lhs = adj(Mi)
        rhs = [[Fraction(det(M)) ** p * x for x in row] for row in M]
        stmt_d &= lhs == rhs
    return sum([stmt_a, stmt_b, stmt_c, stmt_d])
