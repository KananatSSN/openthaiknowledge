"""ข้อ 1 — จุดเอกฐานของ y″ − (x + 2)y′ − y = 0: P₀ = 1 never vanishes, so ไม่มีจุดเอกฐาน; every point is ordinary.

The answer is the empty tuple. Solver and check are in buu73255 ``_sing``.
"""

from otk.sheets.buu73255_math import _sing

PARAMS = {"p0": (1.0, (), False), "p1": (-1.0, ((-2, 1),), False), "p2": (-1.0, (), False)}
ANSWER = ()
VARIANTS = [{"p0": (1.0, ((0, 1),), False)}, {"p0": (1.0, ((-2, 2),), False)}, {"p0": (1.0, ((3, 1),), False)}]


def solve(p0, p1, p2):
    return _sing.classify(p0, p1, p2)


def check(p0, p1, p2):
    return _sing.classify_numeric(p0, p1, p2)
