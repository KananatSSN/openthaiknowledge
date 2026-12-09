"""ข้อ 27 — tangency means (a − 1)x² − 4x + 1 = 0 has a double root: 16 = 4(a − 1), a = 5.

The answer is a. ``p1`` = (b, c) of ax² + bx + c; ``p2`` the other parabola's (A, B, C). ``check`` scans a in quarter steps."""

from fractions import Fraction

PARAMS = {'p1': (-1, 2), 'p2': (1, 3, 1)}
ANSWER = 5
VARIANTS = [{'p2': (1, 1, 1)}, {'p2': (1, 3, 0)}, {'p1': (1, 2)}]


def solve(p1=(-1, 2), p2=(1, 3, 1)):
    db, dc = p1[0] - p2[1], p1[1] - p2[2]
    a = p2[0] + Fraction(db * db, 4 * dc)
    return int(a) if a.denominator == 1 else float(a)


def check(p1=(-1, 2), p2=(1, 3, 1)):
    out = []
    for k in range(-200, 201):
        a = Fraction(k, 4)
        A, B, C = a - p2[0], p1[0] - p2[1], p1[1] - p2[2]
        if A != 0 and B * B - 4 * A * C == 0:
            out.append(a)
    return (int(out[0]) if out[0].denominator == 1 else float(out[0])) if len(out) == 1 else None
