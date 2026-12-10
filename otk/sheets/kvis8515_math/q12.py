"""ข้อ II.4 — the same item as I.7: a + b = 4/3."""

from .q07 import TOL, check, solve  # noqa: F401

PARAMS = {"line": (5, 3, 3), "rhs": 2}
ANSWER = 4 / 3
VARIANTS = [{"line": (2, 1, 4)}, {"rhs": 6}, {"line": (1, -2, 5), "rhs": -1}]
