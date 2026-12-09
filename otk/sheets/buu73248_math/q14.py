"""ข้อ 14 — รูปแบบ y_p สำหรับ x²e^{−x} + x cos 2x กับ (r + 1)²(r² + 4): −1 is a double root, so the first piece is
x²(Ax² + Bx + C)e^{−x}; ±2i are simple roots, so the second is x((Dx + E)cos 2x + (Fx + G)sin 2x).

The answer is, for each forcing piece (polynomial degree n, root r), the powers (s, s + n) of x that y_p uses : ((2, 4), (1, 2)). ``solve`` counts the root in the factored characteristic
equation; ``check`` finds its multiplicity from numpy's polynomial and its derivatives.
"""

import numpy as np

PARAMS = {"pieces": ((2, -1.0), (1, 2j))}
ANSWER = ((2, 4), (1, 2))
VARIANTS = [{"pieces": ((1, 1.0), (0, 2j))}, {"pieces": ((0, -1.0), (2, 1j))}, {"pieces": ((3, 0.0), (1, 3j))}]
CHAR = (-1.0, -1.0, 2j, -2j)


def _mult(r):
    return sum(1 for c in CHAR if abs(c - r) < 1e-12)


def solve(pieces=((2, -1.0), (1, 2j))):
    return tuple((_mult(r), _mult(r) + n) for n, r in pieces)


def check(pieces=((2, -1.0), (1, 2j))):
    poly = np.poly(CHAR)
    out = []
    for n, r in pieces:
        m, p = 0, poly
        while abs(np.polyval(p, r)) < 1e-9:
            m += 1
            p = np.polyder(p)
        out.append((m, m + n))
    return tuple(out)
