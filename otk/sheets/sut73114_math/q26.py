"""ข้อ 26 — r(x) = 2 + 4x: y_p = 1 − 2x, (A, B) = (1, −2). ข้อ 25's family."""

from .q25 import TOL, check, solve  # noqa: F401

PARAMS = {"p": -2.0, "q": -2.0, "a": 2.0, "b": 4.0}
ANSWER = (1.0, -2.0)
VARIANTS = [{"a": 0.0}, {"b": 1.0}, {"q": -4.0}]
