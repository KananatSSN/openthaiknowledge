"""ข้อ 18 — 0.2 × 0.2 × 2 = 0.08 m³ (option 1).

The answer is the volume in m³ for sizes in cm. The item asks for the way to compute it; the answer records its value. ``check`` works in cm³ and converts."""

from fractions import Fraction

PARAMS = {'w': 20, 'ln': 200, 't': 20}
ANSWER = 0.08
VARIANTS = [{'ln': 300}, {'w': 30, 't': 30}, {'w': 10, 'ln': 250, 't': 15}]
TOL = 1e-12


def solve(w=20, ln=200, t=20):
    v = Fraction(w, 100) * Fraction(ln, 100) * Fraction(t, 100)
    return int(v) if v.denominator == 1 else float(v)


def check(w=20, ln=200, t=20):
    return w * ln * t / 1000000
