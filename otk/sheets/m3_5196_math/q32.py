"""ข้อ 32 — 2x² − 2x − 3 = 0 gives x = (2 ± √28)/4 = (1 ± √7)/2 (option 1).

The answer is the sorted roots as floats. ``solve`` uses the quadratic formula; ``check`` numpy."""

PARAMS = {'a': 2, 'b': -2, 'c': -3}
ANSWER = (-0.8228756555322954, 1.8228756555322954)
VARIANTS = [{'c': -5}, {'b': 2}, {'a': 3, 'b': -4, 'c': -2}]
TOL = 1e-9


def solve(a=2, b=-2, c=-3):
    import math
    d = b * b - 4 * a * c
    assert d > 0
    return tuple(sorted(((-b - math.sqrt(d)) / (2 * a), (-b + math.sqrt(d)) / (2 * a))))


def check(a=2, b=-2, c=-3):
    import numpy as np
    return tuple(sorted(float(r.real) for r in np.roots([a, b, c])))
