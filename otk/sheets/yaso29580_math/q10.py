"""ข้อ 1.10 — with A = 5x² + 3x and B = 3x² − 4, A − B = 2x² + 3x + 4 and A³ − B³ − (A − B)³ = 3AB(A − B); A − B has no real root, so the
real roots are 0, −3/5 and ±2/√3, summing to −3/5.

The answer is the sum of the distinct real roots for A = a₂x² + a₁x and B = b₂x² + b₀. ``check`` builds the degree-6 polynomial
and takes its roots with numpy."""

from fractions import Fraction

PARAMS = {'A': (5, 3), 'B': (3, -4)}
ANSWER = -0.6
VARIANTS = [{'A': (4, 3)}, {'B': (2, -9)}, {'A': (7, 2), 'B': (5, -1)}]
TOL = 1e-6
NOTE = 'Variants keep A − B without a real double root shared with A or B.'


def solve(A=(5, 3), B=(3, -4)):
    roots = set()
    a2, a1 = A
    b2, b0 = B
    roots.update({Fraction(0), Fraction(-a1, a2)})
    tot = sum(roots)
    if -b0 * b2 > 0:
        pass                             # ±sqrt(-b0/b2) cancel in the sum
    c2, c1, c0 = a2 - b2, a1, -b0        # A - B
    if c1 * c1 - 4 * c2 * c0 > 0:
        tot += Fraction(-c1, c2)
    elif c1 * c1 - 4 * c2 * c0 == 0:
        tot += Fraction(-c1, 2 * c2)
    v = tot
    return int(v) if v.denominator == 1 else float(v)


def check(A=(5, 3), B=(3, -4)):
    import numpy as np
    PA = np.poly1d([A[0], A[1], 0])
    PB = np.poly1d([B[0], 0, B[1]])
    f = PA ** 3 - PB ** 3 - (PA - PB) ** 3
    rs = []
    for r in f.roots:
        if abs(r.imag) < 1e-7 and all(abs(r.real - s) > 1e-6 for s in rs):
            rs.append(r.real)
    return sum(rs)
