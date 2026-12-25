"""ข้อ 31 — a = 3√2; 16/18 + 1/b² = 1 gives b² = 9 and c = 3. |AF₁||AF₂| = a² − (c·4/a)² = 18 − 8 = 10. The tangent is
2x + y − 9 = 0, d² = 81/5: 162.

``A`` is the point and ``a2`` = a² (the sum of distances is 2a). ``check`` finds the foci by bisection and the tangent from
equal angles."""
import math
from fractions import Fraction

PARAMS = {'A': (4, 1), 'a2': 18}
ANSWER = 162
TOL = 1e-5
VARIANTS = [{'A': (3, 1), 'a2': 12}, {'A': (2, 1), 'a2': 6}, {'A': (4, 2), 'a2': 24}]


def solve(A, a2):
    x, y = A
    b2 = Fraction(y * y) / (1 - Fraction(x * x, a2))
    product = a2 - (a2 - b2) * Fraction(x * x, a2)
    return product / (Fraction(x * x, a2 * a2) + Fraction(y * y) / (b2 * b2))


def check(A, a2):
    x, y = A
    lo, hi = 0.0, math.sqrt(a2)
    for _ in range(100):
        c = (lo + hi) / 2
        lo, hi = (c, hi) if math.dist(A, (c, 0)) + math.dist(A, (-c, 0)) < 2 * math.sqrt(a2) else (lo, c)
    d1, d2 = math.dist(A, (lo, 0)), math.dist(A, (-lo, 0))
    # the normal halves the angle between the lines to the foci
    nx, ny = (lo - x) / d1 + (-lo - x) / d2, -y / d1 - y / d2
    d = abs(nx * x + ny * y) / math.hypot(nx, ny)
    return d * d * d1 * d2
