"""ข้อ 17 — [A : I] ~ [I : P] means P = A⁻¹, so P[a; b; c] = [1; 2; 3]: a + 2b = 1, −b + 2c = 2, a − c = 3, giving c = 2/5 and a = 17/5.

The answer is a. ``solve`` solves P x = v by Cramer's rule; ``check`` inverts P by Gauss–Jordan to get A and
multiplies A v."""

from fractions import Fraction

PARAMS = {'P': ((1, 2, 0), (0, -1, 2), (1, 0, -1)), 'v': (1, 2, 3)}
ANSWER = Fraction(17, 5)
VARIANTS = [{'v': (0, 1, 0)}, {'P': ((2, 0, 1), (1, 1, 0), (0, 3, 1)), 'v': (1, 1, 1)},
            {'P': ((1, 1, 1), (0, 1, 1), (0, 0, 1)), 'v': (4, -2, 7)}]


def _det(m):
    return (m[0][0] * (m[1][1] * m[2][2] - m[1][2] * m[2][1]) - m[0][1] * (m[1][0] * m[2][2] - m[1][2] * m[2][0])
            + m[0][2] * (m[1][0] * m[2][1] - m[1][1] * m[2][0]))


def solve(P=PARAMS['P'], v=(1, 2, 3)):
    m = [[v[i], P[i][1], P[i][2]] for i in range(3)]
    return Fraction(_det(m), _det(P))


def check(P=PARAMS['P'], v=(1, 2, 3)):
    aug = [[Fraction(x) for x in P[i]] + [Fraction(int(i == j)) for j in range(3)] for i in range(3)]
    for col in range(3):
        piv = next(r for r in range(col, 3) if aug[r][col] != 0)
        aug[col], aug[piv] = aug[piv], aug[col]
        aug[col] = [x / aug[col][col] for x in aug[col]]
        for r in range(3):
            if r != col:
                aug[r] = [x - aug[r][col] * y for x, y in zip(aug[r], aug[col])]
    A = [row[3:] for row in aug]
    return sum(A[0][j] * v[j] for j in range(3))
