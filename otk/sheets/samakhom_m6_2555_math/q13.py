"""ข้อ 13 — [B, A] = −[A, B] and 3 is odd, so (1) holds; (2) leaves out [A, D] and [C, B]; (3) is Jacobi's identity. (1) and (3).

``n`` is the size 3. The answer is ((1), (2), (3)). ``check`` tries whole-number matrices."""
from itertools import permutations
from random import Random

PARAMS = {'n': 3}
ANSWER = (True, False, True)
VARIANTS = [{'n': 2}, {'n': 4}, {'n': 5}]


def solve(n):
    return n % 2 == 1, False, True


def check(n):
    rng = Random(7)
    N = range(n)
    mul = lambda X, Y: [[sum(X[i][k] * Y[k][j] for k in N) for j in N] for i in N]
    add = lambda X, Y, s=1: [[X[i][j] + s * Y[i][j] for j in N] for i in N]
    br = lambda X, Y: add(mul(X, Y), mul(Y, X), -1)

    def det(M):
        total = 0
        for p in permutations(N):
            v = -1 if sum(p[i] > p[j] for i in N for j in range(i + 1, n)) % 2 else 1
            for i in N:
                v *= M[i][p[i]]
            total += v
        return total
    good = [True] * 3
    for _ in range(4):
        A, B, C, D = ([[rng.randint(-3, 3) for _ in N] for _ in N] for _ in range(4))
        good[0] &= det(br(A, B)) == -det(br(B, A))
        good[1] &= br(add(A, C), add(B, D)) == add(br(A, B), br(C, D))
        good[2] &= add(br(A, br(B, C)), br(B, br(C, A))) == [[-v for v in row] for row in br(C, br(A, B))]
    return tuple(good)
