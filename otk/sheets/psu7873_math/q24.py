"""ข้อ 24 — both roots of 6x² + 19x + 7 are negative, so x² = a and x² = b have no real solutions: 0.

The answer is the number of real solutions. ``check`` finds the quartic's roots with numpy."""

PARAMS = {'p': (6, 19, 7)}
ANSWER = 0
VARIANTS = [{'p': (1, -5, 6)}, {'p': (1, -1, -6)}, {'p': (2, -3, 1)}]


def solve(p=(6, 19, 7)):
    import math
    A, B, C = p
    d = B * B - 4 * A * C
    roots = {(-B + s * math.sqrt(d)) / (2 * A) for s in (1, -1)} if d >= 0 else set()
    n = 0
    for r in roots:
        n += 2 if r > 0 else (1 if r == 0 else 0)
    return n


def check(p=(6, 19, 7)):
    import numpy as np
    A, B, C = p
    quart = [A, 0, B, 0, C]            # A(x²)² + B x² + C, roots x² = a, b
    rs = [r.real for r in np.roots(quart) if abs(r.imag) < 1e-7]
    uniq = []
    for r in sorted(rs):
        if not uniq or abs(r - uniq[-1]) > 1e-6:
            uniq.append(r)
    return len(uniq)
