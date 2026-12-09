"""ข้อ 7 — จุดเอกฐานของ (x + 1)y″ − x²y′ + 3y = 0: x = −1, regular ((x + 1)P₁/P₀ = −x², (x + 1)²P₂/P₀ = 3(x + 1));
every other point is ordinary. The answer is ((−1, "regular"),). Solver and check are in ``_sing``.
"""

from . import _sing

PARAMS = {"p0": (1.0, ((-1, 1),), False), "p1": (-1.0, ((0, 2),), False), "p2": (3.0, (), False)}
ANSWER = ((-1.0, "regular"),)
VARIANTS = [{"p0": (1.0, ((-1, 2),), False)}, {"p0": (1.0, ((-1, 3),), False)}, {"p0": (1.0, ((-1, 1), (2, 1)), False)}]


def solve(p0, p1, p2):
    return _sing.classify(p0, p1, p2)


def check(p0, p1, p2):
    return _sing.classify_numeric(p0, p1, p2)
