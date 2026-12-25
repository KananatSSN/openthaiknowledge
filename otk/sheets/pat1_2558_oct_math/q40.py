"""ข้อ 40 — the centre is on y = 2x + 1 at the height of the focus: (1, 3), c = 2√5 and b = 2a, so a = 2, b = 4:
4x² − y² − 8x + 6y = 21, and 16 + 1 + 64 + 36 = 117.

The focus is ((k − 1)/2 + c, k), c² = ``c2``, and the right side is ``N``. ``check`` takes four points of the curve and solves
for the coefficients."""
import math
from fractions import Fraction

PARAMS = {'c2': 20, 'k': 3, 'N': 21}
ANSWER = 117
TOL = 1e-5
VARIANTS = [{'N': 42}, {'c2': 45, 'k': 5}, {'c2': 5, 'k': 7, 'N': 10}]


def solve(c2, k, N):
    h, a2 = Fraction(k - 1, 2), Fraction(c2, 5)
    s = N / (4 * a2 - 4 * h * h + k * k)                 # 4x² − y² − 8hx + 2ky = 4a² − 4h² + k²
    return s * s * (16 + 1 + 64 * h * h + 4 * k * k)


def check(c2, k, N):
    h, c = (k - 1) / 2, math.sqrt(c2)
    a = c * math.cos(math.atan(2))                       # the slope of the asymptote is b/a = 2
    foci = ((h - c, k), (h + c, k))

    def right(x):                                        # the point of the curve above the axis at x
        lo, hi = 0.0, 1000.0
        for _ in range(100):
            y = (lo + hi) / 2
            gap = abs(math.dist((x, k + y), foci[0]) - math.dist((x, k + y), foci[1]))
            lo, hi = (y, hi) if gap > 2 * a else (lo, y)
        return x, k + lo
    pts = [(h - a, k), (h + a, k), right(h + 2 * a), right(h - 3 * a)]
    rows = [[x * x, y * y, x, y, float(N)] for x, y in pts]
    for i in range(4):
        j = max(range(i, 4), key=lambda r: abs(rows[r][i]))
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for r in range(4):
            if r != i:
                rows[r] = [u - rows[r][i] * v for u, v in zip(rows[r], rows[i])]
    return sum(r[4] ** 2 for r in rows)
