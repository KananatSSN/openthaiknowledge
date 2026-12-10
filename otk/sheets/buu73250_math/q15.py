"""ข้อ 15 — รูปแบบ y_p สำหรับ x²e^{2x} + cos x กับ (r − 1)(r − 2)³: 2 is a triple root, so x³(A₀x² + A₁x + A₂)e^{2x};
±i are not roots, so B₁cos x + B₂sin x. The answer is the x-powers (s, s + n) per piece: ((3, 5), (0, 0)).
``solve`` counts the root in the factored equation; ``check`` uses numpy's polynomial and its derivatives.
"""

import numpy as np

CHAR = (1.0, 2.0, 2.0, 2.0)
PARAMS = {"pieces": ((2, 2.0), (0, 1j))}
ANSWER = ((3, 5), (0, 0))
VARIANTS = [{"pieces": ((1, 1.0), (0, 2j))}, {"pieces": ((0, 2.0), (2, 0.0))}, {"pieces": ((3, 3.0), (1, 1.0))}]


def _mult(r):
    return sum(1 for c in CHAR if abs(c - r) < 1e-12)


def solve(pieces=((2, 2.0), (0, 1j))):
    return tuple((_mult(r), _mult(r) + n) for n, r in pieces)


def check(pieces=((2, 2.0), (0, 1j))):
    poly = np.poly(CHAR)
    out = []
    for n, r in pieces:
        m, p = 0, poly
        while abs(np.polyval(p, r)) < 1e-9:
            m += 1
            p = np.polyder(p)
        out.append((m, m + n))
    return tuple(out)
