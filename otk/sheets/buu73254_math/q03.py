"""ข้อ 3 — จุดเอกฐานของ x³(x − 3)²y″ + (x − 3)y′ + (x − 2)y = 0: x = 0 irregular (P₁/P₀ = 1/(x³(x − 3)) has a pole of
order 3), x = 3 regular (orders 1 and 2).

The answer is ((0, "irregular"), (3, "regular")). Solver and check are in buu73255 ``_sing``.
"""

from otk.sheets.buu73255_math import _sing

PARAMS = {"p0": (1.0, ((0, 3), (3, 2)), False), "p1": (1.0, ((3, 1),), False), "p2": (1.0, ((2, 1),), False)}
ANSWER = ((0.0, "irregular"), (3.0, "regular"))
VARIANTS = [{"p0": (1.0, ((0, 1), (3, 2)), False)}, {"p0": (1.0, ((0, 3), (3, 3)), False)}, {"p0": (1.0, ((0, 2), (3, 1)), False)}]


def solve(p0, p1, p2):
    return _sing.classify(p0, p1, p2)


def check(p0, p1, p2):
    return _sing.classify_numeric(p0, p1, p2)
