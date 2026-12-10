"""ข้อ 1.22 — c = 0, 4a − 2b = 12 and 4a + 2b = −4 give y = x² − 4x; x² − 4x = 2x − 8 has roots 2 and 4, so Q = (4, 0).

The answer is Q for the second point (−2, y₁) and the line y = 2x − 8. ``check`` solves with numpy."""

from fractions import Fraction

PARAMS = {'y1': 12}
ANSWER = (4, 0)
VARIANTS = [{'y1': 16}, {'y1': 8}, {'y1': 28}]
NOTE = 'Variants keep the second meeting point away from P.'


def solve(y1=12):
    # through (2, -4): 4a + 2b = -4 ; through (-2, y1): 4a - 2b = y1
    a = Fraction(y1 - 4, 8)
    # b = (-4 - y1) / 4, so a x^2 + (b - 2) x + 8 = 0
    # a x^2 + (b - 2) x + 8 = 0 has root 2; the other is 8 / (2a)
    x = 8 / (2 * a)
    y = 2 * x - 8
    return tuple(int(z) if z.denominator == 1 else float(z) for z in (x, y))


def check(y1=12):
    import numpy as np
    a, b = np.linalg.solve(np.array([[4.0, -2.0], [4.0, 2.0]]), np.array([float(y1), -4.0]))
    rs = [r.real for r in np.roots([a, b - 2, 8]) if abs(r.imag) < 1e-9 and abs(r.real - 2) > 1e-6]
    x = rs[0]
    out = (x, 2 * x - 8)
    return tuple(int(round(z)) if abs(z - round(z)) < 1e-9 else z for z in out)
