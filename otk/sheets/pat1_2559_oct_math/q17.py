"""ข้อ 17 — the centre is the vertex (−4, 1); a : b = 2 : 3 and a² + b² = 52 give a = 4, b = 6:
9(y − 1)² − 4(x + 4)² = 144, that is 9y² − 4x² − 32x − 18y − 199 = 0.

The parabola is x² + Dx + Ey + F = 0, ``gap2`` the squared distance between the foci and ``slope`` = (m, n) for m/n. The
answer is the (x, y, constant) coefficients beside n²y² − m²x². ``check`` finds a by bisection and fits three points."""
import math
from fractions import Fraction

PARAMS = {'D': 8, 'E': 4, 'F': 12, 'gap2': 208, 'slope': (2, 3)}
ANSWER = (-32, -18, -199)
TOL = 1e-7
VARIANTS = [{'gap2': 52}, {'D': -6, 'E': 2, 'F': 1}, {'slope': (3, 4), 'gap2': 400}]


def solve(D, E, F, gap2, slope):
    m, n = slope
    h = -Fraction(D, 2)
    k = Fraction(Fraction(D * D, 4) - F, E)
    a2 = Fraction(gap2, 4) * m * m / (m * m + n * n)
    return 2 * m * m * h, -2 * n * n * k, n * n * k * k - m * m * h * h - n * n * a2


def check(D, E, F, gap2, slope):
    m, n = slope
    para = lambda x: -(x * x + D * x + F) / E
    h = (para(-1) - para(1)) / (2 * (para(1) + para(-1) - 2 * para(0)))        # turning point from three heights
    k = para(h)
    lo, hi = 0.0, 1e3
    for _ in range(100):
        a = (lo + hi) / 2
        lo, hi = (a, hi) if 4 * (a * a + (a * n / m) ** 2) < gap2 else (lo, a)
    b = lo * n / m
    pts = ((h, k - lo), (h, k + lo), (h + b, k + lo * math.sqrt(2)))
    rows = [[x, y, 1.0, m * m * x * x - n * n * y * y] for x, y in pts]
    for i in range(3):
        j = max(range(i, 3), key=lambda r: abs(rows[r][i]))
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for r in range(3):
            if r != i:
                rows[r] = [u - rows[r][i] * v for u, v in zip(rows[r], rows[i])]
    return tuple(r[3] for r in rows)
