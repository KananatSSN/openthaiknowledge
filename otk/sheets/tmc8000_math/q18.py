"""ข้อ 18 — With equal tangents from every corner all three differences are sums of the same tangent lengths: all three are true.

``check`` builds such quadrilaterals around the unit circle; sign = 1 reads statement 2 with sums."""
from math import cos, hypot, sin

PARAMS = {'sign': -1}
ANSWER = '1, 2, 3'
VARIANTS = [{'sign': 1}]


def solve(sign=-1):
    # AC − CF = (tangent of A) + (tangent of F) = AE − EF; the sums AC + CF and AE + EF differ
    return '1, 2, 3' if sign < 0 else '1, 3'


def check(sign=-1):
    good = {'1': True, '2': True, '3': True}
    for p, q, r, s in ((-0.9, 0.5, 1.5, 2.6), (-0.7, 0.6, 1.8, 2.7), (-1.0, 0.4, 1.2, 2.5)):
        # tangents at the angles of the points of contact: AB, BF, FD, DA
        def meet(u, v):
            k = 1 / cos((u - v) / 2)
            return k * cos((u + v) / 2), k * sin((u + v) / 2)

        def d(u, v):
            return hypot(u[0] - v[0], u[1] - v[1])
        A, B, F, D = meet(s, p), meet(p, q), meet(q, r), meet(r, s)
        C, E = meet(p, r), meet(q, s)
        # C lies behind B on AB and behind F on DF; E lies behind D on AD and behind F on BF
        assert abs(d(A, C) - d(A, B) - d(B, C)) < 1e-9 and abs(d(D, C) - d(D, F) - d(F, C)) < 1e-9
        assert abs(d(A, E) - d(A, D) - d(D, E)) < 1e-9 and abs(d(B, E) - d(B, F) - d(F, E)) < 1e-9
        good['1'] &= abs(d(A, B) - d(B, F) - d(A, D) + d(D, F)) < 1e-9
        good['2'] &= abs(d(A, C) + sign * d(C, F) - d(A, E) - sign * d(E, F)) < 1e-9
        good['3'] &= abs(d(D, C) - d(C, B) - d(B, E) + d(E, D)) < 1e-9
    return ', '.join(k for k, ok in good.items() if ok)
