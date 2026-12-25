"""ข้อ 26 — A(I − 2B) = 3I, so det(I − 2B) = 27/det A = 108; the determinant is 6 − 12(a + b), so a + b = −17/2.

``check`` picks several a, solves for the b that makes det of A = 3(I − 2B)⁻¹ right, and adds."""
from fractions import Fraction

PARAMS = {'d': Fraction(1, 4), 'k': 3}
ANSWER = Fraction(-17, 2)
VARIANTS = [{'d': Fraction(1, 2)}, {'d': Fraction(-1, 8), 'k': 2}, {'k': 1, 'd': Fraction(1, 6)}]


def solve(d, k):
    return (6 - Fraction(k) ** 3 / d) / 12


def det3(M):
    return (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
            - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
            + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))


def check(d, k):
    sums = set()
    for a in (-3, 0, Fraction(1, 2), 5):
        def inverse_det(b):                             # det(A⁻¹) with A⁻¹ = (I − 2B)/k
            B = ((Fraction(3, 2), 1, -1), (0, 2, 0), (a, 0, b))
            return det3([[Fraction((i == j) - 2 * B[i][j]) / k for j in range(3)] for i in range(3)])
        p, q = inverse_det(0), inverse_det(1)           # linear in b
        b = (1 / d - p) / (q - p)
        assert inverse_det(b) == 1 / d
        sums.add(a + b)
    return sums.pop() if len(sums) == 1 else None
