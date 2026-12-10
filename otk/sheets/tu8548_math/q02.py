"""ข้อ 2 — rational coefficients make 1 ± √2 both roots, so x² − 2x − 1 divides P: P = (x² − 2x − 1)(x² + px + 2) and the x² term
forces p = 0; a = −2, b = −4 (a + b = −6) and x² + 2 is a factor: option 3.

The answer is the option for ก and ข. P is x⁴ + ax³ + c₂x² + bx + c₀. ``check`` solves for a and b from the two conjugate roots and
tests x² + 2 at i√2."""

from fractions import Fraction

PARAMS = {'c2': 1, 'c0': -2, 'claim': -6}
ANSWER = 3
VARIANTS = [{'c2': 3}, {'c0': -3}, {'claim': -5}]


def solve(c2=1, c0=-2, claim=-6):
    q = Fraction(-c0)
    p = (q - 1 - c2) / 2
    a, b = p - 2, -2 * q - p
    g1 = a + b == claim
    g2 = p == 0 and q == 2
    return {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}[(bool(g1), bool(g2))]


def check(c2=1, c0=-2, claim=-6):
    import numpy as np
    rows, rhs = [], []
    for r in (1 - np.sqrt(2), 1 + np.sqrt(2)):
        rows.append([r ** 3, r])
        rhs.append(-(r ** 4 + c2 * r * r + c0))
    a, b = np.linalg.solve(np.array(rows), np.array(rhs))
    z = 1j * np.sqrt(2)
    g1 = abs(a + b - claim) < 1e-9
    g2 = abs(z ** 4 + a * z ** 3 + c2 * z * z + b * z + c0) < 1e-9
    return {(True, False): 1, (False, True): 2, (True, True): 3, (False, False): 4}[(bool(g1), bool(g2))]
