"""ข้อ 40 — Products of involutions or of symmetric matrices need not stay in the set; products of orthogonal matrices do: only ข holds.

``solve`` tests chosen matrices; ``check`` tests all matrices with entries −1, 0, 1. The variant drops AB from statement ค."""
from itertools import product

PARAMS = {'with_product': True}
ANSWER = 3
VARIANTS = [{'with_product': False}]


def solve(with_product=True):
    def mul(A, B):
        (a, b), (c, d) = A
        (e, f), (g, h) = B
        return ((a * e + b * g, a * f + b * h), (c * e + d * g, c * f + d * h))
    P, Q = ((0, 1), (1, 0)), ((1, 0), (0, -1))
    first = mul(mul(P, Q), mul(P, Q)) == ((1, 0), (0, 1))
    AB = mul(P, Q)
    third = AB[0][1] == AB[1][0] or not with_product
    # (AB)⁻¹ = BᵗAᵗ = (AB)ᵗ for orthogonal A, B
    return {(False, False): 3, (False, True): 2}[first, third]


def check(with_product=True):
    M = list(product((-1, 0, 1), repeat=4))

    def mul(A, B):
        return (A[0] * B[0] + A[1] * B[2], A[0] * B[1] + A[1] * B[3], A[2] * B[0] + A[3] * B[2], A[2] * B[1] + A[3] * B[3])

    def turn(A):
        return (A[0], A[2], A[1], A[3])
    unit = (1, 0, 0, 1)
    X = [A for A in M if mul(A, A) == unit]
    Y = [A for A in M if mul(A, turn(A)) == unit]
    Z = [A for A in M if A == turn(A)]
    truth = (all(mul(mul(A, B), mul(A, B)) == unit for A in X for B in X),
             all(mul(mul(A, B), turn(mul(A, B))) == unit for A in Y for B in Y),
             all(A[1] + B[1] == A[2] + B[2] and (not with_product or mul(A, B)[1] == mul(A, B)[2]) for A in Z for B in Z))
    return {(True, True, True): 1, (False, True, True): 2, (False, True, False): 3, (False, False, False): 4}[truth]
