"""ข้อ 22 — modulo x² = 2x + 1, x⁵ ≡ 29x + 12, so a = −29 and 2b = −12: a + b = −35.

The answer is a + b. ``check`` solves at the two roots 1 ± √2 with numpy."""

from fractions import Fraction

PARAMS = {'p': 2, 'q': 1, 'deg': 5}
ANSWER = -35
VARIANTS = [{'deg': 4}, {'p': 1}, {'q': 2}]
TOL = 1e-6


def solve(p=2, q=1, deg=5):
    # reduce x^deg modulo x^2 = p x + q
    a1, a0 = Fraction(1), Fraction(0)    # x^1
    for _ in range(deg - 1):
        a1, a0 = a1 * p + a0, a1 * q
    a, b = -a1, -a0 / 2
    v = a + b
    return int(v) if v.denominator == 1 else float(v)


def check(p=2, q=1, deg=5):
    import numpy as np
    rs = np.roots([1, -p, -q])
    M = np.array([[r, 2.0] for r in rs])
    a, b = np.linalg.solve(M, np.array([-r ** deg for r in rs]))
    v = float(np.real(a + b))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
