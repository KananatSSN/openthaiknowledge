"""ข้อ 18 — A = (AB)⁻¹(ABA) = [1 0; −1 1] and B = A⁻¹(AB) = [1 2; 4 6]. BAB = [7 10; 22 32] as in ก, and AB ≠ BA gives ข:
both are right.

ABA and the matrix claimed for BAB vary; AB = [1 2; 3 4]. ``check`` searches the columns of A and B."""
from fractions import Fraction

PARAMS = {'ABA': ((-1, 2), (-1, 4)), 'claim': ((7, 10), (22, 32))}
ANSWER = 'กข'
VARIANTS = [{'claim': ((7, 10), (15, 22))}, {'ABA': ((1, 2), (3, 4)), 'claim': ((7, 10), (15, 22))},
            {'ABA': ((2, 4), (6, 8))}]
AB = ((1, 2), (3, 4))


def mul(X, Y):
    return tuple(tuple(sum(X[i][k] * Y[k][j] for k in (0, 1)) for j in (0, 1)) for i in (0, 1))


def solve(ABA, claim):
    def inv(M):
        d = Fraction(M[0][0] * M[1][1] - M[0][1] * M[1][0])
        return ((M[1][1] / d, -M[0][1] / d), (-M[1][0] / d, M[0][0] / d))
    A = mul(inv(AB), ABA)
    B = mul(inv(A), AB)
    return ('ก' if mul(B, AB) == claim else '') + ('ข' if mul(B, A) != AB else '') or 'ไม่มี'


def check(ABA, claim):
    halves = [Fraction(k, 2) for k in range(-16, 17)]

    def find(M, N):                                      # the X with MX = N, one column at a time
        cols = []
        for j in (0, 1):
            fits = [(x, y) for x in halves for y in halves
                    if all(M[i][0] * x + M[i][1] * y == N[i][j] for i in (0, 1))]
            assert len(fits) == 1
            cols.append(fits[0])
        return tuple(zip(*cols))
    A = find(AB, ABA)
    B = find(A, AB)
    minus = tuple(tuple(A[i][j] - B[i][j] for j in (0, 1)) for i in (0, 1))
    plus = tuple(tuple(A[i][j] + B[i][j] for j in (0, 1)) for i in (0, 1))
    a2, b2 = mul(A, A), mul(B, B)
    differ = mul(minus, plus) != tuple(tuple(a2[i][j] - b2[i][j] for j in (0, 1)) for i in (0, 1))
    return ('ก' if mul(mul(B, A), B) == claim else '') + ('ข' if differ else '') or 'ไม่มี'
