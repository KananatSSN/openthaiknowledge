"""ข้อ 4 — The angle at C is 90°, so AC = 8 and the area is 24.

``check`` finds C on the circle; bc is the 6."""
from math import sqrt

PARAMS = {'bc': 6}
ANSWER = 24
TOL = 1e-6
VARIANTS = [{'bc': 5}]


def solve(bc=6):
    return bc * sqrt(100 - bc * bc) / 2


def check(bc=6):
    # A(−5, 0), B(5, 0): x² + y² = 25 and (x − 5)² + y² = bc²
    x = (50 - bc * bc) / 10
    return 10 * sqrt(25 - x * x) / 2

