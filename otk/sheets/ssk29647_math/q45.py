"""ข้อ 2.10 — the terms reduce to (y + 2) + (y + 2) with y ≠ −1, 2; so y = −2 and its opposite is 2.

The answer is the opposite of the solution. ``check`` scans y and evaluates the original fractions."""

from fractions import Fraction

PARAMS = {'p': (1, 3, 2), 'q': (1, 0, -4)}
ANSWER = 2
VARIANTS = [{'p': (1, 4, 3)}, {'q': (1, 1, -6)}, {'p': (1, 5, 6), 'q': (1, 1, -6)}]


def solve(p=(1, 3, 2), q=(1, 0, -4)):
    import numpy as np
    f = lambda y: np.polyval(p, y) / (y + 1) + np.polyval(q, y) / (y - 2)
    num = np.polyadd(np.polymul(p, [1, -2]), np.polymul(q, [1, 1]))
    roots = [r.real for r in np.roots(num) if abs(r.imag) < 1e-9 and abs(r.real + 1) > 1e-9 and abs(r.real - 2) > 1e-9]
    roots = sorted({round(r, 9) for r in roots if abs(f(r)) < 1e-6})
    v = -roots[0] if len(roots) == 1 else None
    return v if v is None else (int(round(v)) if abs(v - round(v)) < 1e-9 else v)


def check(p=(1, 3, 2), q=(1, 0, -4)):
    sols = []
    for i in range(-20000, 20001):
        y = Fraction(i, 1000)
        if y in (-1, 2):
            continue
        val = (p[0] * y * y + p[1] * y + p[2]) / (y + 1) + (q[0] * y * y + q[1] * y + q[2]) / (y - 2)
        if val == 0:
            sols.append(y)
    v = -sols[0] if len(sols) == 1 else None
    return v if v is None else (int(v) if v.denominator == 1 else float(v))
