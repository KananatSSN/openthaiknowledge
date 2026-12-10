"""ข้อ 30 — 20 more items cost 1,000 more: 50 each plus 1,200 fixed; 120 items cost 7,200 (60 each), and 25% profit means 75 baht.

The answer is the price per item. ``check`` solves with numpy."""

from fractions import Fraction

PARAMS = {'pts': ((60, 4200), (80, 5200)), 'n': 120, 'profit': 25}
ANSWER = 75
VARIANTS = [{'n': 200}, {'profit': 50}, {'pts': ((60, 4200), (80, 5000))}]
TOL = 1e-6


def solve(pts=((60, 4200), (80, 5200)), n=120, profit=25):
    (n1, c1), (n2, c2) = pts
    per = Fraction(c2 - c1, n2 - n1)
    fixed = c1 - per * n1
    v = (fixed + per * n) / n * (100 + profit) / 100
    return int(v) if v.denominator == 1 else float(v)


def check(pts=((60, 4200), (80, 5200)), n=120, profit=25):
    import numpy as np
    (n1, c1), (n2, c2) = pts
    f, p = np.linalg.solve(np.array([[1.0, n1], [1.0, n2]]), np.array([c1, c2], float))
    v = float((f + p * n) / n * (1 + profit / 100))
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
