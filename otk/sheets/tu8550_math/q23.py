"""ข้อ 23 — integer coefficients make 2 ± √5 both roots, so P = (x − 1)(x² − 4x − 1); since P(1) = 0, a + b + c = −1.

The answer is a + b + c. The roots are r and p ± √d. ``check`` multiplies the factors with numpy."""

PARAMS = {'r': 1, 'p': 2, 'd': 5}
ANSWER = -1
VARIANTS = [{'r': 2}, {'r': 3, 'p': 1, 'd': 2}, {'r': -1, 'p': 3, 'd': 7}]


def solve(r=1, p=2, d=5):
    v = (1 - r) * (1 - 2 * p + p * p - d) - 1
    return v


def check(r=1, p=2, d=5):
    import numpy as np
    c = np.polymul([1, -r], [1, -2 * p, p * p - d])
    return int(round(c[1] + c[2] + c[3]))
