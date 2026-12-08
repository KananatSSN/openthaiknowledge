"""ข้อ 28 — L⁻¹{1/(s + 1)³} = x²e^{−x}/2: (n, a, k/n!) = (2, −1, 1/2) (same family as sut73112_math ข้อ 18; its solve and check)."""

from otk.sheets.sut73112_math.q18 import check, solve  # noqa: F401
from otk.sheets.sut73112_math.q18 import TOL  # noqa: F401

PARAMS = {"k": 1.0, "a": -1.0, "n": 2}
ANSWER = (2, -1.0, 0.5)
VARIANTS = [{"a": 1.0}, {"k": 2.0}, {"n": 3}]
