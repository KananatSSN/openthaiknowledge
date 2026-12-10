"""ข้อ 7 — 150 more people cost 48,000 more: 320 baht each plus 1,500 fixed; 300 people cost 97,500, less the 4,500 fund, is 310 each.

The answer is the share. ``check`` solves the two conditions with numpy."""

from fractions import Fraction

PARAMS = {'pts': ((100, 33500), (250, 81500)), 'n': 300, 'fund': 4500}
ANSWER = 310
VARIANTS = [{'n': 200}, {'fund': 7500}, {'pts': ((100, 33500), (250, 80000))}]
TOL = 1e-6


def solve(pts=((100, 33500), (250, 81500)), n=300, fund=4500):
    (n1, c1), (n2, c2) = pts
    v_ = Fraction(c2 - c1, n2 - n1)
    f = c1 - v_ * n1
    v = (f + v_ * n - fund) / n
    return int(v) if v.denominator == 1 else float(v)


def check(pts=((100, 33500), (250, 81500)), n=300, fund=4500):
    import numpy as np
    (n1, c1), (n2, c2) = pts
    f, v_ = np.linalg.solve(np.array([[1.0, n1], [1.0, n2]]), np.array([c1, c2], float))
    v = float((f + v_ * n - fund) / n)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
