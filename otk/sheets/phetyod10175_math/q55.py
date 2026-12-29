"""ข้อ 55 — f′(x) = 784 − 280x and f″ = −280: 744 + 280 = 1024.

The printed key gives −40, which leaves out Σa³ and f″. ``check`` differentiates numerically."""
from math import sqrt

PARAMS = {'n': 7}
ANSWER = 1024
VARIANTS = [{'n': 4}]
TOL = 1e-3


def solve(n=7):
    cubes, squares = (n * (n + 1) // 2) ** 2, n * (n + 1) * (2 * n + 1) // 6
    return cubes - 2 * squares / 7 + 2 * squares


def check(n=7):
    def f(x):
        return sum(a ** 3 * x - (a * x) ** 2 for a in range(1, n + 1))
    h, p, q = 1e-3, 1 / 7, sqrt(7)
    return (f(p + h) - f(p - h)) / (2 * h) - (f(q + h) - 2 * f(q) + f(q - h)) / h ** 2
