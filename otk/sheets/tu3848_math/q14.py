"""ข้อ 14 — a, b and 1/(ab) have e₁ = 12, e₂ = (144 − 54)/2 = 45 and e₃ = 1, so the cube sum is e₁³ − 3e₁e₂ + 3e₃ = 111.

The answer is the value. ``check`` finds the roots of t³ − 12t² + 45t − 1 with numpy."""

from fractions import Fraction

PARAMS = {'p1': 12, 'p2': 54}
ANSWER = 111
VARIANTS = [{'p2': 60}, {'p1': 10, 'p2': 40}, {'p1': 6, 'p2': 20}]
TOL = 1e-6


def solve(p1=12, p2=54):
    e2 = Fraction(p1 * p1 - p2, 2)
    v = p1 ** 3 - 3 * p1 * e2 + 3
    return int(v) if v.denominator == 1 else float(v)


def check(p1=12, p2=54):
    import numpy as np
    e2 = (p1 * p1 - p2) / 2
    r = np.roots([1, -p1, e2, -1])
    v = float(np.real(sum(r ** 3)))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
