"""ข้อ 30 — L⁻¹{s/(s² + 4s − 5)} = (eˣ + 5e^{−5x})/6 (same family as sut73112_math ข้อ 19; its solve and check)."""

from otk.sheets.sut73112_math.q19 import check, solve  # noqa: F401
from otk.sheets.sut73112_math.q19 import TOL  # noqa: F401

PARAMS = {"c": 1.0, "d": 0.0, "p": 4.0, "q": -5.0}
ANSWER = (1.0, 1 / 6, -5.0, 5 / 6)
VARIANTS = [{"d": 1.0}, {"q": 3.0}, {"p": 1.0, "q": -6.0}]
