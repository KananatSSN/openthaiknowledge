"""ข้อ 5.2 — 1 − √−7 in Z[√−7]: N = 8; a proper factor would have norm 2 (none: a² + 7b² = 2 has no solution) or 4 (only ±2, and
(1 − √−7)/2 ∉ Z[√−7]): irreducible (ssru72746 ข้อ 16.2 with d = 7)."""

from otk.sheets.ssru72746_math.q23 import NOTE, check, solve  # noqa: F401

PARAMS = {"x": (1, -1), "d": 7}
ANSWER = "irreducible"
VARIANTS = [{"x": (2, 0)}, {"x": (8, 0)}, {"x": (3, 1)}]
