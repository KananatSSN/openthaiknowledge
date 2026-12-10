"""ข้อ 4 — an equation has exactly one solution for some a when its x² coefficient can vanish with the x coefficient non-zero, or its
discriminant can vanish with the x² coefficient non-zero: ax² + 4x − a (a = 0), ax² − 4x − 4 (a = 0 or −1) and 4x² + 4x + a² (a = ±1)
qualify; 4x² + ax − 4 and 4x² + a²x − 4 never do. Three.

Each equation is (A, B, C), each a polynomial in a as coefficients from the constant up. ``solve`` finds the candidate a from the roots
of A and of the discriminant; ``check`` scans a over a grid of exact values and counts distinct real roots.
"""

from fractions import Fraction

import numpy as np

PARAMS = {"eqs": (((0, 1), (4,), (0, -1)), ((4,), (0, 1), (-4,)), ((0, 1), (-4,), (-4,)), ((4,), (4,), (0, 0, 1)), ((4,), (0, 0, 1), (-4,)))}
ANSWER = 3
VARIANTS = [{"eqs": (((0, 1), (4,), (0, -1)), ((4,), (0, 1), (4,)), ((0, 1), (-4,), (-4,)), ((4,), (4,), (0, 0, 1)), ((4,), (0, 0, 1), (-4,)))},
            {"eqs": (((1,), (0, 1), (1,)), ((1,), (2,), (3,)))}, {"eqs": (((1,), (0, 2), (1,)), ((0, 1), (0, 1), (1,)), ((1,), (0,), (1,)))}]


def _ev(poly, a):
    return sum(c * a ** i for i, c in enumerate(poly))


def _mul(p, q):
    out = [0] * (len(p) + len(q) - 1)
    for i, x in enumerate(p):
        for j, y in enumerate(q):
            out[i + j] += x * y
    return out


def _real_roots(poly):
    while len(poly) > 1 and poly[-1] == 0:
        poly = poly[:-1]
    if len(poly) == 1:
        return []
    return [r.real for r in np.roots(list(reversed(poly))) if abs(r.imag) < 1e-9]


def solve(eqs=PARAMS["eqs"]):
    count = 0
    for A, B, C in eqs:
        disc = [x - y for x, y in zip(*[p + [0] * 8 for p in (_mul(B, B), [4 * c for c in _mul(A, C)])])]
        cands = _real_roots(list(A)) + _real_roots(disc)
        ok = any((abs(_ev(A, a)) < 1e-9 and abs(_ev(B, a)) > 1e-9) or (abs(_ev(A, a)) > 1e-9 and abs(_ev(disc, a)) < 1e-6) for a in cands)
        count += ok
    return count


def check(eqs=PARAMS["eqs"]):
    count = 0
    grid = [Fraction(k, 4) for k in range(-80, 81)]
    for A, B, C in eqs:
        hit = False
        for a in grid:
            p, q, r = _ev(A, a), _ev(B, a), _ev(C, a)
            if p == 0:
                n = 1 if q != 0 else (0 if r != 0 else 2)
            else:
                d = q * q - 4 * p * r
                n = 1 if d == 0 else (2 if d > 0 else 0)
            hit = hit or n == 1
        count += hit
    return count
