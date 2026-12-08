"""ข้อ 19 — y″ + 6y′ − 9y = x e^{−3x}: −3 is not a root, y_p = (A + Bx)e^{−3x} → powers (0, 1) (same family as sut73112_math ข้อ 09; its solve and check)."""

from otk.sheets.sut73112_math.q09 import check, solve  # noqa: F401


PARAMS = {"p": 6.0, "q": -9.0, "r": -3.0, "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"r": 3.0}, {"n": 2}, {"p": 6.0, "q": 9.0}]
