"""ข้อ 8 — 2 + √−3 in Z[√−3]: N = 7 is prime, so it is irreducible (ssru72746 ข้อ 16.2)."""

from otk.sheets.ssru72746_math.q23 import check, solve  # noqa: F401

PARAMS = {"x": (2, 1), "d": 3}
ANSWER = "irreducible"
VARIANTS = [{"x": (4, 0)}, {"x": (5, 0)}, {"x": (1, 1)}]
