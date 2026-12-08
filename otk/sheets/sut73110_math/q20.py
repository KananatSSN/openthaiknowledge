"""ข้อ 20 — r(x) = e^{−3x}cos x: −3 ± i are not roots, y_p = e^{−3x}(A cos x + B sin x) → (0, 0) (same family as sut73112_math ข้อ 09; its solve and check)."""

from otk.sheets.sut73112_math.q09 import check, solve  # noqa: F401


PARAMS = {"p": 6.0, "q": -9.0, "r": complex(-3, 1), "n": 0}
ANSWER = (0, 0)
VARIANTS = [{"r": complex(-3, 2)}, {"n": 1}, {"q": 10.0}]
