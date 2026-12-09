"""ข้อ 6 — จุดเอกฐานของ x²(x − 1)²y″ + (sin x)y′ + (x − 1)y = 0: x = 0 regular (x·sin x/(x²(x − 1)²) and
x²(x − 1)/(x²(x − 1)²) are analytic there), x = 1 irregular (P₁/P₀ has a pole of order 2); every other point is ordinary.

The answer is ((0, "regular"), (1, "irregular")). Solver and check are in ``_sing``.
"""

from . import _sing

PARAMS = {"p0": (1.0, ((0, 2), (1, 2)), False), "p1": (1.0, (), True), "p2": (1.0, ((1, 1),), False)}
ANSWER = ((0.0, "regular"), (1.0, "irregular"))
VARIANTS = [{"p0": (1.0, ((0, 2), (1, 1)), False)}, {"p0": (1.0, ((0, 3), (1, 2)), False)},
            {"p2": (1.0, (), False), "p0": (1.0, ((0, 1), (1, 3)), False)}]


def solve(p0, p1, p2):
    return _sing.classify(p0, p1, p2)


def check(p0, p1, p2):
    return _sing.classify_numeric(p0, p1, p2)
