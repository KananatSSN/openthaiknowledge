"""ข้อ 15 — n = 2 already breaks each statement (n = 1 breaks ค: 1/2 ≠ 1 + 1), so all three are wrong.

``sizes`` are the values of n considered. ``solve`` gives one counterexample to each statement; ``check`` searches all
matrices with entries −1, 0, 1."""
from fractions import Fraction
from itertools import product

PARAMS = {'sizes': (1, 2)}
ANSWER = 'ไม่มี'
VARIANTS = [{'sizes': (1,)}, {'sizes': (2,)}, {'sizes': (2, 1)}]


def det(M):
    return M[0][0] if len(M) == 1 else M[0][0] * M[1][1] - M[0][1] * M[1][0]


def mul(X, Y):
    n = range(len(X))
    return [[sum(X[i][k] * Y[k][j] for k in n) for j in n] for i in n]


def plus(X, Y, s=1):
    return [[a + s * b for a, b in zip(r, t)] for r, t in zip(X, Y)]


def inverse(M):
    d = Fraction(det(M))
    return [[1 / d]] if len(M) == 1 else [[M[1][1] / d, -M[0][1] / d], [-M[1][0] / d, M[0][0] / d]]


def solve(sizes):
    a = b = True
    if 2 in sizes:
        X, Y = [[0, 1], [0, 0]], [[0, 0], [1, 0]]
        a = det(plus(mul(X, Y), mul(Y, X), -1)) == 0
        eye, D = [[1, 0], [0, 1]], [[-1, 0], [0, 0]]
        b = not (det(eye) != 0 and det(D) == 0) or det(plus(eye, D)) != 0
    eye = [[int(i == j) for j in range(sizes[0])] for i in range(sizes[0])]
    c = inverse(plus(eye, eye)) == plus(inverse(eye), inverse(eye))
    return ''.join(n for n, t in zip('กขค', (a, b, c)) if t) or 'ไม่มี'


def check(sizes):
    ok = [True] * 3
    for n in sizes:
        every = [[list(e[i * n:i * n + n]) for i in range(n)] for e in product((-1, 0, 1), repeat=n * n)]
        for A in every:
            for B in every:
                S = plus(A, B)
                if det(plus(mul(A, B), mul(B, A), -1)) != 0:
                    ok[0] = False
                if det(A) != 0 and det(B) == 0 and det(S) == 0:
                    ok[1] = False
                if ok[2] and det(A) != 0 and det(B) != 0 and det(S) != 0:
                    ok[2] = inverse(S) == plus(inverse(A), inverse(B))
    return ''.join(m for m, t in zip('กขค', ok) if t) or 'ไม่มี'
