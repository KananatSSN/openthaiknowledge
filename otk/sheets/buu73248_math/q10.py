"""ข้อ 10 — y‴ − 2y″ − y′ + 2y = 0: r³ − 2r² − r + 2 = (r − 2)(r² − 1), roots −1, 1, 2; y = C₁e^{2x} + C₂eˣ + C₃e^{−x}.

The answer is the sorted roots. ``solve`` tests the integer divisors of the constant term and deflates; ``check`` takes
the eigenvalues of the companion matrix.
"""

import numpy as np

PARAMS = {"coeffs": (1.0, -2.0, -1.0, 2.0)}
ANSWER = (-1.0, 1.0, 2.0)
VARIANTS = [{"coeffs": (1.0, -6.0, 11.0, -6.0)}, {"coeffs": (1.0, 0.0, -7.0, 6.0)}, {"coeffs": (1.0, 2.0, -5.0, -6.0)}]
TOL = 1e-9


def solve(coeffs=(1.0, -2.0, -1.0, 2.0)):
    c0 = int(abs(coeffs[-1]))
    roots = [float(r) for d in range(1, c0 + 1) if c0 % d == 0 for r in (d, -d)
             if sum(c * r ** (3 - i) for i, c in enumerate(coeffs)) == 0]
    return tuple(sorted(roots))


def check(coeffs=(1.0, -2.0, -1.0, 2.0)):
    a = np.zeros((3, 3))
    a[0, :] = -np.array(coeffs[1:]) / coeffs[0]
    a[1, 0] = a[2, 1] = 1.0
    return tuple(sorted(float(z.real) for z in np.linalg.eigvals(a)))
