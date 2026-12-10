"""ข้อ 2 — the line through (−3, 0) and (0, 3) meets the line through (0, 0) and (4, −2) at (−2, 1) (option 2).

Each line is given by two points read from the graph. The answer is the crossing point. ``check`` intersects parametrically."""

from fractions import Fraction

PARAMS = {'l1': ((-3, 0), (0, 3)), 'l2': ((0, 0), (4, -2))}
ANSWER = (-2, 1)
VARIANTS = [{'l1': ((-4, 0), (0, 4))}, {'l2': ((0, 0), (2, -2))}, {'l1': ((0, 1), (1, 3)), 'l2': ((0, 4), (4, 0))}]
TOL = 1e-9


def solve(l1=((-3, 0), (0, 3)), l2=((0, 0), (4, -2))):
    def line(P, Q):
        (x1, y1), (x2, y2) = P, Q
        return (Fraction(y2 - y1), Fraction(x1 - x2), Fraction(y2 - y1) * x1 + Fraction(x1 - x2) * y1)
    (a, b, c), (d, e, f) = line(*l1), line(*l2)
    det = a * e - b * d
    x, y = (c * e - b * f) / det, (a * f - c * d) / det
    num = lambda v: int(v) if v.denominator == 1 else float(v)
    return (num(x), num(y))


def check(l1=((-3, 0), (0, 3)), l2=((0, 0), (4, -2))):
    import numpy as np
    (P, Q), (R, T) = (np.array(p, dtype=float) for p in l1), (np.array(p, dtype=float) for p in l2)
    st = np.linalg.solve(np.column_stack([Q - P, -(T - R)]), R - P)
    X = P + st[0] * (Q - P)
    num = lambda v: int(round(v)) if abs(v - round(v)) < 1e-9 else float(v)
    return (num(X[0]), num(X[1]))
