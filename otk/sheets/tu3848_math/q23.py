"""ข้อ 23 — the cyclic system has a unique solution (gcd(3, 10) = 1); solving gives x₁₀ + x₁ = 111.

The answer is x₁₀ + x₁. ``solve`` eliminates with exact fractions; ``check`` uses numpy."""

from fractions import Fraction

PARAMS = {'rhs': (18, 29, 40, 51, 62, 73, 84, 95, 106, 117)}
ANSWER = 111
VARIANTS = [{'rhs': (18, 29, 40, 51, 62, 73, 84, 95, 106, 120)}, {'rhs': (3, 3, 3, 3, 3, 3, 3, 3, 3, 3)}, {'rhs': (1, 2, 3, 4, 5, 6, 7, 8, 9, 10)}]
TOL = 1e-6


def solve(rhs=(18, 29, 40, 51, 62, 73, 84, 95, 106, 117)):
    n = len(rhs)
    M = [[Fraction(1 if (j - i) % n < 3 else 0) for j in range(n)] + [Fraction(rhs[i])] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if M[r][c] != 0)
        M[c], M[piv] = M[piv], M[c]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [a - f * b for a, b in zip(M[r], M[c])]
    x = [M[i][n] / M[i][i] for i in range(n)]
    v = x[-1] + x[0]
    return int(v) if v.denominator == 1 else float(v)


def check(rhs=(18, 29, 40, 51, 62, 73, 84, 95, 106, 117)):
    import numpy as np
    n = len(rhs)
    A = np.array([[1.0 if (j - i) % n < 3 else 0.0 for j in range(n)] for i in range(n)])
    x = np.linalg.solve(A, np.array(rhs, float))
    v = float(x[-1] + x[0])
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
