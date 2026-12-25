"""ข้อ 26 — AB⁻¹ = B⁻¹A means BA = AB, so a = d and b = c. ab = 3 and −3(a² − b²) = −24 give a = 3, b = 1: the sum is 8.

``prod`` is abcd and ``det`` is det(AᵗB). ``check`` finds a by bisection and tests the matrix condition."""
import math

PARAMS = {'prod': 9, 'det': -24}
ANSWER = 8
TOL = 1e-7
VARIANTS = [{'prod': 36, 'det': -15}, {'prod': 16, 'det': -45}, {'prod': 25, 'det': 72}]


def solve(prod, det):
    m = -det / 3                                         # a² − b² = m and a²b² = prod
    a2 = (m + math.sqrt(m * m + 4 * prod)) / 2
    return 2 * (math.sqrt(a2) + math.sqrt(prod / a2))


def check(prod, det):
    A = ((1, 2), (2, 1))
    mul = lambda X, Y: tuple(tuple(sum(X[i][k] * Y[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))
    d2 = lambda X: X[0][0] * X[1][1] - X[0][1] * X[1][0]
    make = lambda a: ((a, math.sqrt(prod) / a), (math.sqrt(prod) / a, a))
    lo, hi = 1e-3, 1e3
    for _ in range(200):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if d2(mul(A, make(a))) > det else (lo, a)
    B = make(lo)
    D = d2(B)
    inv = ((B[1][1] / D, -B[0][1] / D), (-B[1][0] / D, B[0][0] / D))
    left, right = mul(A, inv), mul(inv, A)
    assert all(abs(left[i][j] - right[i][j]) < 1e-9 for i in (0, 1) for j in (0, 1))
    return sum(map(sum, B))
