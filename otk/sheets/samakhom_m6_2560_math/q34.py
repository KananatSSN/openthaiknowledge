"""ข้อ 34 — A⁻¹ + (B⁻¹ − A)⁻¹ = A⁻¹B⁻¹(B⁻¹ − A)⁻¹, whose inverse is (B⁻¹ − A)BA = A − ABA.

``A`` and ``B`` are examples on which the answer shows A − ABA. ``check`` works the printed form out with inverses."""
from fractions import Fraction

PARAMS = {'A': ((1, 2), (0, 3)), 'B': ((2, 1), (1, 1))}
ANSWER = ((-3, -15), (-3, -12))
VARIANTS = [{'A': ((2, 0), (1, 1)), 'B': ((1, 3), (0, 2))}, {'A': ((1, 0, 2), (0, 1, 0), (1, 1, 1)), 'B': ((2, 1, 0), (0, 3, 1), (1, 0, 1))},
            {'B': ((0, 1), (-1, 5))}]


def times(P, Q):
    return tuple(tuple(sum(p * q for p, q in zip(row, col)) for col in zip(*Q)) for row in P)


def solve(A, B):
    return tuple(tuple(x - y for x, y in zip(r, s)) for r, s in zip(A, times(times(A, B), A)))


def check(A, B):
    n = len(A)

    def inverse(M):
        M = [[Fraction(v) for v in row] + [Fraction(int(i == j)) for j in range(n)] for i, row in enumerate(M)]
        for c in range(n):
            k = next(i for i in range(c, n) if M[i][c])
            M[c], M[k] = M[k], M[c]
            M[c] = [v / M[c][c] for v in M[c]]
            for i in range(n):
                if i != c:
                    M[i] = [v - M[i][c] * w for v, w in zip(M[i], M[c])]
        return [row[n:] for row in M]
    gap = [[x - y for x, y in zip(r, s)] for r, s in zip(inverse(B), A)]
    total = [[x + y for x, y in zip(r, s)] for r, s in zip(inverse(A), inverse(gap))]
    return tuple(tuple(row) for row in inverse(total))
