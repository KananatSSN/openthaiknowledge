"""ข้อ 10–13 — ∫(x² + 9x − 7)/(x³ − 2x² + x − 2) dx. ข้อ 10: รากของ x³ − 2x² + x − 2 = (x − 2)(x² + 1).

The cubics have integer coefficients and a leading 1. ``solve`` tries the integer divisors of the constant term (rational roots) and keeps the real roots;
``check`` uses ``numpy.roots``. The answer is the real roots: (2,).
"""

import numpy as np

PARAMS = {"coeffs": (1.0, -2.0, 1.0, -2.0)}
ANSWER = (2.0,)
VARIANTS = [{"coeffs": (1.0, -1.0, 1.0, -1.0)}, {"coeffs": (1.0, 3.0, 4.0, 12.0)}, {"coeffs": (1.0, -3.0, 4.0, -12.0)}]


def solve(coeffs=(1.0, -2.0, 1.0, -2.0)):
    c0 = int(abs(coeffs[-1]))
    roots = []
    for d in range(1, c0 + 1):
        if c0 % d == 0:
            for x in (d, -d):
                if sum(c * x ** (3 - i) for i, c in enumerate(coeffs)) == 0:
                    roots.append(float(x))
    return tuple(sorted(roots))


def check(coeffs=(1.0, -2.0, 1.0, -2.0)):
    return tuple(sorted(round(float(z.real), 9) for z in np.roots(coeffs) if abs(z.imag) < 1e-9))
