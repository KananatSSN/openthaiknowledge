"""ข้อ 5 — for 2 < x < 3 the base is under 1: x² + 2 > 2x + 10 needs x > 4, none. For x > 3: x² − 2x − 8 < 0 gives 3 < x < 4. A = (3, 4)
lies in (2.5, 4), choice 3.

The right exponent is 2x + ``c``. The answer lists the intervals that hold A. ``check`` tests a grid."""
from math import log, sqrt

PARAMS = {'c': 10}
ANSWER = (3,)
VARIANTS = [{'c': 9}, {'c': 17}, {'c': 7}]
ENDS = ((2, 3), (3.5, 5), (2.5, 4), (4, 7))


def solve(c):
    root = 1 + sqrt(1 + c - 2)                            # x² − 2x + 2 − c = 0
    lo, hi = min(3, root), max(3, root)
    return tuple(i for i, (u, v) in enumerate(ENDS, 1) if u <= lo + 1e-12 and hi <= v + 1e-12)


def check(c):
    A = [x for x in (2 + k / 1000 for k in range(1, 20000)) if (x * x + 2) * log(x - 2) < (2 * x + c) * log(x - 2) - 1e-12]
    assert A
    return tuple(i for i, (u, v) in enumerate(ENDS, 1) if all(u < x < v for x in A))
