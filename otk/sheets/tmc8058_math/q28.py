"""ข้อ 28 — f = (x² + 4x + 9)(x − 2)(px + q) with p + q = −6 and q − p = −12: f(−2) = 5 · (−4) · (−15) = 300.

``check`` solves the five linear conditions on the coefficients; r is the remainder 84."""
from fractions import Fraction

PARAMS = {'r': 84}
ANSWER = 300
VARIANTS = [{'r': 42}]


def solve(r=84):
    total, gap = -r / 14, -216 / 18
    q, p = (total + gap) / 2, (total - gap) / 2
    return 5 * -4 * (-2 * p + q)


def check(r=84):
    # powers of w = −2 + √5 i written as real part and multiple of √5 i
    powers = [(1, 0)]
    for _ in range(4):
        a, b = powers[-1]
        powers.append((-2 * a - 5 * b, a - 2 * b))
    rows = [[w[k] for w in powers[::-1]] + [0] for k in (0, 1)]
    rows += [[x ** e for e in (4, 3, 2, 1, 0)] + [v] for x, v in ((2, 0), (1, r), (-1, 216))]
    M = [[Fraction(v) for v in row] for row in rows]
    for i in range(5):
        j = next(k for k in range(i, 5) if M[k][i])
        M[i], M[j] = M[j], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for k in range(5):
            if k != i:
                M[k] = [v - M[k][i] * w for v, w in zip(M[k], M[i])]
    return float(sum(M[i][5] * (-2) ** (4 - i) for i in range(5)))
