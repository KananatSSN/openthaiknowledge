"""ข้อ 2.1 — flower = 3, sun = 7, yin-yang = 9, diamond = 5, square = 11: K = 26, L = 32 and K × L = 832.

The answer is K × L. ``solve`` peels one symbol at a time; ``check`` solves the line equations with numpy."""

from fractions import Fraction

PARAMS = {'r1': 12, 'r2': 28, 'c1': 20, 'c2': 22, 'c4': 34}
ANSWER = 832
VARIANTS = [{'r1': 16}, {'c4': 30}, {'r2': 30, 'c2': 24}]


def solve(r1=12, r2=28, c1=20, c2=22, c4=34):
    f = Fraction(r1, 4)
    s = (c1 - 2 * f) / 2
    y = (r2 - f - s) / 2
    d = (c2 - f - y) / 2
    q = (c4 - f - y) / 2
    K = s + d + f + q
    L = s + d + y + q
    v = K * L
    return int(v) if v.denominator == 1 else float(v)


def check(r1=12, r2=28, c1=20, c2=22, c4=34):
    import numpy as np
    # unknowns: flower, yin-yang, sun, diamond, square
    A = [[4, 0, 0, 0, 0], [1, 2, 1, 0, 0], [2, 0, 2, 0, 0], [1, 1, 0, 2, 0], [1, 1, 0, 0, 2]]
    f, y, s, d, q = np.linalg.solve(A, [r1, r2, c1, c2, c4])
    v = (s + d + f + q) * (s + d + y + q)
    return int(round(v)) if abs(v - round(v)) < 1e-9 else v
