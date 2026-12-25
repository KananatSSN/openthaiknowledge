"""ข้อ 26 — det(ABC) = 8, so det(AB) ≠ 0, while the 3 × 3 matrix BA has determinant 0: ก is wrong. AB = (ABC)C⁻¹ = [1 2; 3 4] and
CAB = [5 6; 7 10], not [5 7; 6 10]: ข is wrong.

``M`` is ABC (not singular) and ``claim`` the matrix in ข. ``check`` searches for AB and builds actual A and B."""
from fractions import Fraction
from itertools import product

PARAMS = {'M': ((1, 6), (1, 14)), 'claim': ((5, 7), (6, 10))}
ANSWER = 'ไม่มี'
VARIANTS = [{'claim': ((5, 6), (7, 10))}, {'M': ((0, 4), (0, 4)), 'claim': ((1, 1), (3, 3))},
            {'M': ((-1, 6), (2, 4)), 'claim': ((1, 1), (5, 3))}]
C = ((-1, 2), (1, 2))


def mul(X, Y):
    return tuple(tuple(sum(a * b for a, b in zip(row, col)) for col in zip(*Y)) for row in X)


def solve(M, claim):
    inv = ((Fraction(-1, 2), Fraction(1, 2)), (Fraction(1, 4), Fraction(1, 4)))
    # det(BA) = 0, and det(AB) = det M/det C for this C
    first = M[0][0] * M[1][1] == M[0][1] * M[1][0]
    return ('ก' if first else '') + ('ข' if mul(C, mul(M, inv)) == claim else '') or 'ไม่มี'


def check(M, claim):
    halves = [Fraction(k, 4) for k in range(-24, 25)]
    rows = [next((x, y) for x, y in product(halves, repeat=2) if (-x + y, 2 * x + 2 * y) == row) for row in M]
    A = ((1, 0, 0), (0, 1, 0))
    first = True
    for last in product((-1, 0, 2), repeat=2):
        B = (rows[0], rows[1], last)
        AB, BA = mul(A, B), mul(B, A)
        assert mul(AB, C) == M
        det3 = sum(BA[0][i] * (BA[1][(i + 1) % 3] * BA[2][(i + 2) % 3] - BA[1][(i + 2) % 3] * BA[2][(i + 1) % 3])
                   for i in range(3))
        first &= AB[0][0] * AB[1][1] - AB[0][1] * AB[1][0] - det3 == 0
    return ('ก' if first else '') + ('ข' if mul(C, rows) == claim else '') or 'ไม่มี'
