"""ข้อ 1 — จุดเอกฐานของ x²(1 − x²)y″ + (2/x)y′ + 4y = 0: P₀ = −x²(x − 1)(x + 1). At x = 0, P₁/P₀ = −2/(x³(x − 1)(x + 1))
has a pole of order 3: irregular. At x = ±1 the orders are 1 and 1: regular.

The answer is ((−1, "regular"), (0, "irregular"), (1, "regular")). Solver and check are in buu73255 ``_sing``.
"""

from otk.sheets.buu73255_math import _sing

PARAMS = {"p0": (-1.0, ((0, 2), (1, 1), (-1, 1)), False), "p1": (2.0, ((0, -1),), False), "p2": (4.0, (), False)}
ANSWER = ((-1.0, "regular"), (0.0, "irregular"), (1.0, "regular"))
VARIANTS = [{"p1": (2.0, ((0, 1),), False)}, {"p0": (-1.0, ((0, 2), (1, 2), (-1, 1)), False)},
            {"p0": (-1.0, ((0, 1), (1, 1), (-1, 1)), False), "p1": (2.0, (), False)}]


def solve(p0, p1, p2):
    return _sing.classify(p0, p1, p2)


def check(p0, p1, p2):
    return _sing.classify_numeric(p0, p1, p2)
