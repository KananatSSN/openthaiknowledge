"""ข้อ 10 — the tangent length gives 25 + (4 − k)² − k² = 1, k = 5. The asymptote CA has slope 1/5 = a/5, a = 1:
(y − 5)² − x²/25 = 1, that is x² − 25y² + 250y − 600 = 0.

A and the tangent length t are given. The answer is (M, E, F) in x² − My² + Ey + F = 0. ``check`` finds k by bisection
and fits M, E, F to the two vertices and one more point of the hyperbola."""
from fractions import Fraction

PARAMS = {'A': (-5, 4), 't': 1}
ANSWER = (25, 250, -600)
TOL = 1e-7
VARIANTS = [{'A': (-3, 1)}, {'A': (6, 2), 't': 2}, {'A': (4, 5), 't': 3}]


def solve(A, t):
    p, q = A
    k = Fraction(p * p + q * q - t * t, 2 * q)
    M = Fraction(p * p) / (k - q) ** 2                   # (b/a)² with b = k
    return M, 2 * M * k, k * k - M * k * k


def check(A, t):
    p, q = A
    gap = lambda k: p * p + (q - k) ** 2 - k * k - t * t
    lo, hi = 0.0, 1e4
    for _ in range(100):
        k = (lo + hi) / 2
        lo, hi = (k, hi) if gap(k) > 0 else (lo, k)
    k = lo
    a = abs((k - q) / p) * k
    pts = ((0, k - a), (0, k + a), (k, k + a * 2 ** 0.5))
    rows = [[-y * y, y, 1.0, -x * x] for x, y in pts]
    for i in range(3):
        j = max(range(i, 3), key=lambda r: abs(rows[r][i]))
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for r in range(3):
            if r != i:
                rows[r] = [u - rows[r][i] * v for u, v in zip(rows[r], rows[i])]
    return tuple(r[3] for r in rows)
