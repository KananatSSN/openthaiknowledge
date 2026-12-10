"""ข้อ 31 — x² − 3x + 1 = 0 gives x = (3 ± √5)/2 (option 2).

The answer is the sorted roots as floats. ``solve`` uses the quadratic formula; ``check`` numpy."""

PARAMS = {'a': 1, 'b': -3, 'c': 1}
ANSWER = (0.3819660112501051, 2.618033988749895)
VARIANTS = [{'c': -1}, {'b': -5}, {'a': 2, 'b': -7, 'c': 2}]
TOL = 1e-9


def solve(a=1, b=-3, c=1):
    import math
    d = b * b - 4 * a * c
    assert d > 0
    return tuple(sorted(((-b - math.sqrt(d)) / (2 * a), (-b + math.sqrt(d)) / (2 * a))))


def check(a=1, b=-3, c=1):
    import numpy as np
    return tuple(sorted(float(r.real) for r in np.roots([a, b, c])))
