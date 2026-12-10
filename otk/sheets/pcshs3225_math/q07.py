"""ข้อ 1.7 — adding the three pair weighings counts each animal twice: (10 + 20 + 24)/2 = 27 kg.

The answer is the total. ``check`` solves for each animal with numpy."""

from fractions import Fraction

PARAMS = {'cr': 10, 'rd': 20, 'dc': 24}
ANSWER = 27
VARIANTS = [{'dc': 26}, {'cr': 12}, {'cr': 8, 'rd': 14, 'dc': 16}]


def solve(cr=10, rd=20, dc=24):
    v = Fraction(cr + rd + dc, 2)
    return int(v) if v.denominator == 1 else float(v)


def check(cr=10, rd=20, dc=24):
    import numpy as np
    w = np.linalg.solve([[1, 1, 0], [0, 1, 1], [1, 0, 1]], [cr, rd, dc])   # cat, rabbit, dog
    s = w.sum()
    return int(round(s)) if abs(s - round(s)) < 1e-9 else float(s)
