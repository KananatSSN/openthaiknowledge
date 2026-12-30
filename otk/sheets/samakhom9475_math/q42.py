"""ข้อ 42 — x = y = z = 1 solves the system and det A = −40 is not 0, so the sum is 3.

``check`` uses elimination; b is the second number of B."""
from fractions import Fraction

PARAMS = {'b': 20}
ANSWER = 3
VARIANTS = [{'b': 22}]


def solve(b=20):
    # x + 2y = 3 turns the second row into 18 + 2z = b
    z = (b - 18) / 2
    y = (12 - 7 * z) / 5
    return 3 - 2 * y + y + z


def check(b=20):
    M = [[Fraction(v) for v in r] for r in ((4, 8, 0, 12), (6, 12, 2, b), (0, 5, 7, 12))]
    for i in range(3):
        p = next(r for r in range(i, 3) if M[r][i])
        M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(3):
            if r != i:
                M[r] = [v - M[r][i] * w for v, w in zip(M[r], M[i])]
    return float(sum(r[3] for r in M))
