"""ข้อ 36 — a + c = 7, b = −2c and 2a + b = 6 give a = 5, b = −4, c = 2; ∫₀¹ (45x² − 12x + 2) dx = 11.

``s`` = f(−1) + f(1), ``t`` = f′(0) + f″(0), and the integrand is f(kx). ``check`` solves the three conditions by
elimination and integrates by Simpson's rule."""
from fractions import Fraction

PARAMS = {'s': 14, 't': 6, 'k': 3}
ANSWER = 11
VARIANTS = [{'s': 10}, {'t': 2, 'k': 2}, {'s': 6, 't': 10, 'k': 5}]


def solve(s, t, k):
    a, c = Fraction(s + t, 4), Fraction(s - t, 4)
    return a * k * k / 3 - c * k + c                     # b = −2c


def check(s, t, k):
    # f(−1) + f(1) = s;  f′(1) − 2f(1) = 0;  f′(0) + f″(0) = t
    M = [[Fraction(v) for v in row] for row in ((2, 0, 2, s), (0, -1, -2, 0), (2, 1, 0, t))]
    for i in range(3):
        p = next(r for r in range(i, 3) if M[r][i] != 0)
        M[i], M[p] = M[p], M[i]
        M[i] = [v / M[i][i] for v in M[i]]
        for r in range(3):
            if r != i:
                M[r] = [x - M[r][i] * y for x, y in zip(M[r], M[i])]
    a, b, c = (row[3] for row in M)
    f = lambda x: a * x * x + b * x + c
    return (f(0) + 4 * f(Fraction(k, 2)) + f(k)) / 6
