"""ข้อ 2.3 — adding the two purchases gives 8 balls of each kind for 3316.80, so 5 of each cost 2073 baht.

The answer is the cost. Amounts are in satang. ``check`` solves for each price with numpy."""

from fractions import Fraction

PARAMS = {'p1': (5, 3, 152300), 'p2': (3, 5, 179380), 'k': 5}
ANSWER = 2073
VARIANTS = [{'k': 10}, {'p2': (3, 5, 179220)}, {'p1': (5, 3, 160300)}]


def solve(p1=(5, 3, 152300), p2=(3, 5, 179380), k=5):
    v = Fraction(p1[2] + p2[2], 8) * k / 100
    return int(v) if v.denominator == 1 else float(v)


def check(p1=(5, 3, 152300), p2=(3, 5, 179380), k=5):
    import numpy as np
    v, f = np.linalg.solve([p1[:2], p2[:2]], [p1[2], p2[2]])
    t = k * (v + f) / 100
    return int(round(t)) if abs(t - round(t)) < 1e-9 else round(t, 6)
