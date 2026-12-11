"""ข้อ 17 — expanding the given determinant on its last row: −12b + 6c = 24, so c − 2b = 4. Cramer: D = −3 and
Dₓ = 6b − 3c = −3(c − 2b) = −12, so x = 4.

The given determinant's value is G, so x = G/6. ``check`` picks concrete a, b, c meeting the condition (two different
choices) and solves the system by elimination."""
from fractions import Fraction

PARAMS = {'G': 24}
ANSWER = 4
VARIANTS = [{'G': -24}, {'G': 0}, {'G': 30}]

M = ((2, 1, 2), (1, 1, -1), (3, 2, -2))


def det3(X):
    return (X[0][0] * (X[1][1] * X[2][2] - X[1][2] * X[2][1])
            - X[0][1] * (X[1][0] * X[2][2] - X[1][2] * X[2][0])
            + X[0][2] * (X[1][0] * X[2][1] - X[1][1] * X[2][0]))


def solve(G=24):
    D = det3(M)                                         # −3
    # Dₓ = det[[a,1,2],[b,1,−1],[c,2,−2]] = 6b − 3c; the given det = −12b + 6c = G
    return Fraction(-G, 2 * D)


def check(G=24):
    xs = set()
    for a, b in ((Fraction(5), Fraction(1)), (Fraction(-2), Fraction(7))):
        c = None
        for cc in range(-200, 201):
            if det3(((2, -1, -2), (2, 2, 4), (a, b, Fraction(cc, 2)))) == G:
                c = Fraction(cc, 2)
        R = [[Fraction(v) for v in row] + [r] for row, r in zip(M, (a, b, c))]
        for i in range(3):
            p = next(j for j in range(i, 3) if R[j][i] != 0)
            R[i], R[p] = R[p], R[i]
            R[i] = [v / R[i][i] for v in R[i]]
            for j in range(3):
                if j != i:
                    R[j] = [u - R[j][i] * w for u, w in zip(R[j], R[i])]
        xs.add(R[0][3])
    return xs.pop() if len(xs) == 1 else None
