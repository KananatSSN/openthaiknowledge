"""ข้อ 22 — y″ − 4y′ + 3y = 2553x e^{−3x}: −3 is not a root → (0, 1) (same family as sut73112_math ข้อ 09; its solve and check)."""

from otk.sheets.sut73112_math.q09 import check, solve  # noqa: F401


PARAMS = {"p": -4.0, "q": 3.0, "r": -3.0, "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"r": 1.0}, {"n": 2}, {"p": 6.0, "q": 9.0}]
