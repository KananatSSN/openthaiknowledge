"""ข้อ 13 — with u = 2x² + x − 1 and v = x² + 3x − 5, u + v = 3x² + 4x − 6, so u² + v² = (u + v)² means uv = 0: roots of u add to
−1/2 and of v to −3, total −7/2.

The answer is the sum of the solutions. ``solve`` adds the two quadratics' root sums; ``check`` finds the quartic's real roots
numerically."""

from fractions import Fraction

PARAMS = {'u': (2, 1, -1), 'v': (1, 3, -5)}
ANSWER = -3.5
VARIANTS = [{'v': (1, 3, 1)}, {'u': (1, -5, 6)}, {'u': (1, 0, -4), 'v': (2, -1, -3)}]
TOL = 1e-6


def solve(u=(2, 1, -1), v=(1, 3, -5)):
    s = 0
    for a, b, c in (u, v):
        if b * b - 4 * a * c > 0:
            s += Fraction(-b, a)
        elif b * b - 4 * a * c == 0:
            s += Fraction(-b, 2 * a)
    return float(s)


def check(u=(2, 1, -1), v=(1, 3, -5)):
    import numpy as np
    p = np.polysub(np.polymul(np.polyadd(u, v), np.polyadd(u, v)), np.polyadd(np.polymul(u, u), np.polymul(v, v)))
    roots = sorted(r.real for r in np.roots(p) if abs(r.imag) < 1e-7)
    uniq = []
    for r in roots:
        if not uniq or abs(r - uniq[-1]) > 1e-6:
            uniq.append(r)
    return sum(uniq)
