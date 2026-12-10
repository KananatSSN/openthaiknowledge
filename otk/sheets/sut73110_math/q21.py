"""ข้อ 21 — y″ − 4y′ + 3y = 2010x e^{3x}: 3 is a simple root → (1, 2) (same family as sut73112_math ข้อ 09; its solve and check)."""

from otk.sheets.sut73112_math.q09 import check, solve  # noqa: F401


PARAMS = {"p": -4.0, "q": 3.0, "r": 3.0, "n": 1}
ANSWER = (1, 2)
VARIANTS = [{"r": 1.0}, {"n": 0}, {"r": 2.0}]
