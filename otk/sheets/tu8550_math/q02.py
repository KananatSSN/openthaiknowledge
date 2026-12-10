"""ข้อ 2 — x = 22 − 2y, y = 12 − 2z, z = 14 − 2x give x = 6, y = 8, z = 2: z < x < y (option 3).

The answer is the option. ``check`` solves the system with numpy."""

from fractions import Fraction

PARAMS = {'c': (11, 6, 7), 'k': 2, 'opts': ('xyz', 'yxz', 'zxy', 'zyx')}
ANSWER = 3
VARIANTS = [{'c': (12, 6, 7)}, {'c': (3, 6, 7)}, {'k': 3}]


def solve(c=(11, 6, 7), k=2, opts=('xyz', 'yxz', 'zxy', 'zyx')):
    a, b, cc = c
    # x = k(a - y), y = k(b - z), z = k(cc - x)
    k_ = Fraction(k)
    x = (k_ * a - k_ * k_ * b + k_ ** 3 * cc) / (1 + k_ ** 3)
    z = k_ * (cc - x)
    y = k_ * (b - z)
    order = "".join(n for n, _ in sorted(zip("xyz", (x, y, z)), key=lambda t: t[1]))
    return opts.index(order) + 1 if order in opts else 0


def check(c=(11, 6, 7), k=2, opts=('xyz', 'yxz', 'zxy', 'zyx')):
    import numpy as np
    a, b, cc = c
    A = np.array([[1.0, k, 0], [0, 1.0, k], [k, 0, 1.0]])
    x, y, z = np.linalg.solve(A, np.array([k * a, k * b, k * cc], float))
    order = "".join(n for n, _ in sorted(zip("xyz", (x, y, z)), key=lambda t: t[1]))
    return opts.index(order) + 1 if order in opts else 0
