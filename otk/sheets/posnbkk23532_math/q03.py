"""ข้อ 3 — (3 − 5x) + (4x + 5) = 8 − x, so the equation holds exactly when (3 − 5x)(4x + 5) ≥ 0: −5/4 ≤ x ≤ 3/5, and 5a − 4b = 3 + 5 = 8.

The answer is 5a − 4b for |(p + r) − (q + s)x| = |p − qx| + |sx + r| style with p = 3, q = 5, r = 5, s = 4. ``check`` scans x."""

from fractions import Fraction

PARAMS = {'p': 3, 'q': 5, 'r': 5, 's': 4}
ANSWER = 8
VARIANTS = [{'p': 6}, {'r': 2}, {'q': 2, 's': 3}]
TOL = 1e-3
NOTE = "The left side is |8 − x| = |(3 + 5) − (5 − 4)x|; the check's grid has step 0.001."


def solve(p=3, q=5, r=5, s=4):
    a = Fraction(p, q)
    b = Fraction(-r, s)
    v = 5 * max(a, b) - 4 * min(a, b)
    return int(v) if v.denominator == 1 else float(v)


def check(p=3, q=5, r=5, s=4):
    f = lambda x: abs((p + r) + (s - q) * x) - abs(p - q * x) - abs(s * x + r)
    xs = [i / 1000 for i in range(-20000, 20001)]
    sol = [x for x in xs if abs(f(x)) < 1e-9]
    v = 5 * max(sol) - 4 * min(sol)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
