"""ข้อ 2 — จุดเอกฐานของ (1 − x)y″ + y = 0: x = 1, regular ((x − 1)²·1/(1 − x) is analytic); others ordinary.

The answer is ((1, "regular"),). Solver and check are in buu73255 ``_sing``.
"""

from otk.sheets.buu73255_math import _sing

PARAMS = {"p0": (-1.0, ((1, 1),), False), "p1": None, "p2": (1.0, (), False)}
ANSWER = ((1.0, "regular"),)
VARIANTS = [{"p0": (-1.0, ((1, 2),), False)}, {"p0": (-1.0, ((1, 3),), False)}, {"p0": (1.0, ((1, 1), (-1, 1)), False)}]


def solve(p0, p1, p2):
    return _sing.classify(p0, p1, p2)


def check(p0, p1, p2):
    return _sing.classify_numeric(p0, p1, p2)
