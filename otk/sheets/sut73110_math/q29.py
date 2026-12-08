"""ข้อ 29 — L⁻¹{s/(s² + 4s + 5)} = e^{−2x}(cos x − 2 sin x) (same family as sut73112_math ข้อ 20; its solve and check)."""

from otk.sheets.sut73112_math.q20 import check, solve  # noqa: F401


PARAMS = {"c": 1.0, "d": 0.0, "a": 2.0, "b": 5.0}
ANSWER = (-2.0, 1.0, 1.0, -2.0)
VARIANTS = [{"d": 1.0}, {"b": 13.0}, {"a": 1.0}]
