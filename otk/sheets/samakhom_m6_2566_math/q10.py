"""ข้อ 10 — squaring twice gives (x − y)² − 2x − 2y + 1 = 0, with B² − 4AC = 0: a parabola.

``p`` is the power ½ in xᵖ + yᵖ = 1. ``check`` tests how the curve meets straight lines: a conic is cut by the far directions of its kind."""
from fractions import Fraction

PARAMS = {'p': Fraction(1, 2)}
ANSWER = 'พาราโบลา'
VARIANTS = [{'p': 2}, {'p': -1}, {'p': 1}]


def solve(p):
    if p == 1:
        return 'เส้นตรง'
    a, b, c = {Fraction(1, 2): (1, -2, 1), 2: (1, 0, 1), -1: (0, 1, 0)}[p]
    d = b * b - 4 * a * c
    return 'พาราโบลา' if d == 0 else 'วงกลม' if a == c and b == 0 else 'วงรีที่ไม่ใช่วงกลม' if d < 0 else 'ไฮเพอร์โบลา'


def check(p):
    # exact points on the curve, then the square part (a, b, c) from second differences along it
    T = [Fraction(k, 9) for k in range(1, 9)]
    if p == 2:
        P = [((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)) for t in T]
    else:
        P = [(t ** int(1 / p), (1 - t) ** int(1 / p)) for t in T]
    if all((x - P[0][0]) * (P[1][1] - P[0][1]) == (y - P[0][1]) * (P[1][0] - P[0][0]) for x, y in P):
        return 'เส้นตรง'
    for a in (0, 1):
        for b in range(-3, 4):
            for c in range(-1, 2):
                # is ax² + bxy + cy² a straight-line function dx + ey + f on all points?
                q = [a * x * x + b * x * y + c * y * y for x, y in P]
                if not (a or b or c):
                    continue
                (x0, y0), (x1, y1), (x2, y2) = P[:3]
                det = (x1 - x0) * (y2 - y0) - (x2 - x0) * (y1 - y0)
                d = ((q[1] - q[0]) * (y2 - y0) - (q[2] - q[0]) * (y1 - y0)) / det
                e = ((x1 - x0) * (q[2] - q[0]) - (x2 - x0) * (q[1] - q[0])) / det
                if all(v == q[0] + d * (x - x0) + e * (y - y0) for v, (x, y) in zip(q, P)):
                    D = b * b - 4 * a * c
                    return ('พาราโบลา' if D == 0 else 'ไฮเพอร์โบลา' if D > 0 else 'วงกลม' if a == c and b == 0
                            else 'วงรีที่ไม่ใช่วงกลม')
    return None
