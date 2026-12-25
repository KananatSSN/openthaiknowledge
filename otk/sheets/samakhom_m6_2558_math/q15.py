"""ข้อ 15 — squaring twice gives x² − 2xy + y² − 2x − 2y + 1 = 0 with B² − 4AC = 0: a parabola.

``p`` is the power ½ in xᵖ + yᵖ = 1. ``check`` puts a conic through exact points."""
from fractions import Fraction

PARAMS = {'p': Fraction(1, 2)}
ANSWER = 'พาราโบลา'
VARIANTS = [{'p': 1}, {'p': 2}, {'p': -1}]


def name(d):
    return 'พาราโบลา' if d == 0 else 'วงรี' if d < 0 else 'ไฮเพอร์โบลา'


def solve(p):
    if p == 1:
        return 'เส้นตรง'
    a, b, c = {Fraction(1, 2): (1, -2, 1), 2: (1, 0, 1), -1: (0, 1, 0)}[p]
    return name(b * b - 4 * a * c)


def check(p):
    T = [Fraction(k, 7) for k in range(1, 7)]
    if p == 2:
        P = [((1 - t * t) / (1 + t * t), 2 * t / (1 + t * t)) for t in T]
    else:
        P = [((t ** int(1 / p)), (1 - t) ** int(1 / p)) for t in T]
    rows = [[x * x, x * y, y * y, x, y, Fraction(1)] for x, y in P]
    pivots, r = [], 0
    for c in range(6):
        k = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if k is None:
            continue
        rows[r], rows[k] = rows[k], rows[r]
        rows[r] = [v / rows[r][c] for v in rows[r]]
        for i in range(len(rows)):
            if i != r:
                rows[i] = [v - rows[i][c] * w for v, w in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
    if len(pivots) < 5:
        return 'เส้นตรง'                                   # more than one conic holds the points
    free = next(c for c in range(6) if c not in pivots)
    v = [Fraction(int(c == free)) for c in range(6)]
    for i, c in enumerate(pivots):
        v[c] = -rows[i][free]
    return name(v[1] * v[1] - 4 * v[0] * v[2])
