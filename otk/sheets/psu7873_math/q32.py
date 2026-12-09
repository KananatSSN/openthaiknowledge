"""ข้อ 32 — a + b + c = 0 makes a² − b² − c² = 2bc (and so on), so the sum is (a + b + c)/(2abc) = 0.

The answer is the sum. ``p``, ``q`` from x³ + px + q. ``check`` uses numpy's roots."""

PARAMS = {'p': -2025, 'q': 2568}
ANSWER = 0
VARIANTS = [{'q': 100}, {'p': -50, 'q': 30}, {'p': -7, 'q': 6}]
NOTE = 'The cubic has no x² term, so the roots add to zero for every p, q (variants keep three real roots).'


def solve(p=-2025, q=2568):
    return 0 * (p + q)


def check(p=-2025, q=2568):
    import numpy as np
    a, b, c = np.roots([1, 0, p, q]).real
    v = 1 / (a * a - b * b - c * c) + 1 / (b * b - c * c - a * a) + 1 / (c * c - a * a - b * b)
    return int(round(v)) if abs(v) < 1e-9 else v
