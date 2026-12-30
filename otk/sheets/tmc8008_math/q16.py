"""ข้อ 16 — With A(0, 0), P = (12/7, 4/7) and Q = (3, 1/4): ABP has 8/7 and GBQ 1/8, so AGQP = 8/7 − 1/8 = 57/56.

``check`` uses the formula for polygons; n is the length AB."""
from fractions import Fraction

PARAMS = {'n': 4}
ANSWER = 57 / 56
TOL = 1e-12
VARIANTS = [{'n': 5}]


def solve(n=4):
    # AB : DH = n : (n − 1), so P is n/(2n − 1) of the height above AB
    return n * n / (2 * n - 1) / 2 - 1 / n / 2


def check(n=4):
    # AH: y = x/(n − 1); BD: y = 1 − x/n; GH: x = n − 1
    x = Fraction(n * (n - 1), 2 * n - 1)
    pts = [(0, 0), (n - 1, 0), (n - 1, Fraction(1, n)), (x, x / (n - 1))]
    return float(abs(sum(a[0] * b[1] - a[1] * b[0] for a, b in zip(pts, pts[1:] + pts[:1]))) / 2)

