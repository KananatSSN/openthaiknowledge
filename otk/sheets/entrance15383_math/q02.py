"""ข้อ 2 — x² − 11x + 28 = 0 gives 7 and 4.

``check`` tests quarters in the printed equation."""
from math import sqrt

PARAMS = {'a': 5, 'b': 3}
ANSWER = 1.75
VARIANTS = [{'b': -1}, {'a': 9}]


def solve(a=5, b=3):
    # x² − (2a + 1)x + a² + b = 0
    r = sqrt((2 * a + 1) ** 2 - 4 * (a * a + b))
    return (2 * a + 1 + r) / (2 * a + 1 - r)


def check(a=5, b=3):
    x2, x1 = [k / 4 for k in range(4 * b, 400) if abs(abs(k / 4 - a) - sqrt(k / 4 - b)) < 1e-9]
    return x1 / x2
