"""ข้อ 15 — the angle at C is a right angle, so AB is a diameter; with CA = CB the centre is the foot of the perpendicular
from C, (0, 1), and r² = 5: x² + y² − 2y − 4 = 0.

The line is y = mx + k. The answer is (D, E, F) of x² + y² + Dx + Ey + F = 0. ``check`` turns A through 90° about C onto the
line and fits the circle to A, B and C."""
from fractions import Fraction

PARAMS = {'C': (-2, 2), 'm': 2, 'k': 1}
ANSWER = (0, -2, -4)
VARIANTS = [{'C': (3, 0)}, {'m': -1, 'k': 4}, {'C': (1, 5), 'm': 3, 'k': -2}]


def solve(C, m, k):
    x = Fraction(C[0] + m * (C[1] - k), 1 + m * m)
    y = m * x + k
    return -2 * x, -2 * y, x * x + y * y - (C[0] - x) ** 2 - (C[1] - y) ** 2


def check(C, m, k):
    def turned(t):                                       # A = (t, mt + k), B = C + the quarter turn of CA
        dx, dy = t - C[0], m * t + k - C[1]
        return C[0] - dy, C[1] + dx
    miss = lambda t: turned(t)[1] - m * turned(t)[0] - k
    t = Fraction(miss(0)) / (miss(0) - miss(1))
    pts = ((t, m * t + k), turned(t), C)
    rows = [[Fraction(x), Fraction(y), Fraction(1), -(x * x + y * y)] for x, y in pts]
    for i in range(3):
        j = next(r for r in range(i, 3) if rows[r][i] != 0)
        rows[i], rows[j] = rows[j], rows[i]
        rows[i] = [v / rows[i][i] for v in rows[i]]
        for r in range(3):
            if r != i:
                rows[r] = [u - rows[r][i] * v for u, v in zip(rows[r], rows[i])]
    return tuple(r[3] for r in rows)
