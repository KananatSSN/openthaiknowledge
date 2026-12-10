"""ข้อ 18 — each small triangle is similar to ABC with ratio r/h, which makes its perimeter equal to one side, so x + y + z = 2T/r = 40.

The answer is x + y + z for area T and inradius r. ``check`` builds a right triangle with that area and inradius and intersects the
three parallels."""

from fractions import Fraction

PARAMS = {'T': 60, 'r': 3}
ANSWER = 40
VARIANTS = [{'r': 2}, {'T': 84, 'r': 3}, {'T': 30, 'r': 2}]
TOL = 1e-9


def solve(T=60, r=3):
    v = Fraction(2 * T, r)
    return int(v) if v.denominator == 1 else float(v)


def check(T=60, r=3):
    import math
    s = T / r
    c = s - T / s
    p = 2 * s - c
    a = (p + math.sqrt(p * p - 4 * 2 * T)) / 2
    b = p - a
    A, B, C = (0.0, b), (0.0, 0.0), (a, 0.0)   # right angle at B
    Oc = (r, r)
    def meet(P, d, U, V):
        e = (V[0] - U[0], V[1] - U[1])
        den = d[0] * e[1] - d[1] * e[0]
        t = ((U[0] - P[0]) * e[1] - (U[1] - P[1]) * e[0]) / den
        return (P[0] + t * d[0], P[1] + t * d[1])
    def per(*pts):
        return sum(math.dist(pts[i], pts[(i + 1) % 3]) for i in range(3))
    dir_ = lambda U, V: (V[0] - U[0], V[1] - U[1])
    P, Q = meet(Oc, dir_(A, C), A, B), meet(Oc, dir_(A, C), B, C)
    M, N = meet(Oc, dir_(A, B), A, C), meet(Oc, dir_(A, B), B, C)
    R, S_ = meet(Oc, dir_(B, C), A, B), meet(Oc, dir_(B, C), A, C)
    v = per(Oc, P, R) + per(Oc, N, Q) + per(Oc, M, S_)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
