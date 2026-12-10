"""ข้อ 28 — (x + 5)² = 11x + 37 becomes x² − x − 12 = 0, whose roots multiply to −12 (option 4).

The answer is the product of the roots for (x + h)² = px + q. ``check`` finds the roots numerically."""

PARAMS = {'h': 5, 'p': 11, 'q': 37}
ANSWER = -12
VARIANTS = [{'q': 40}, {'p': 9}, {'h': 2, 'p': 3, 'q': 10}]
TOL = 1e-9


def solve(h=5, p=11, q=37):
    return h * h - q


def check(h=5, p=11, q=37):
    import numpy as np
    r = np.roots([1, 2 * h - p, h * h - q])
    v = float(np.prod(r).real)
    return int(round(v)) if abs(v - round(v)) < 1e-6 else v
