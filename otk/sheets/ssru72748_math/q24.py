"""ข้อ 16.2 — 3 − √−2 in Z[√−2]: N = 9 + 2 = 11 is prime, so it is irreducible (ssru72746 ข้อ 16.2 with d = 2)."""

from otk.sheets.ssru72746_math.q23 import NOTE, check, solve  # noqa: F401

PARAMS = {"x": (3, -1), "d": 2}
ANSWER = "irreducible"
VARIANTS = [{"x": (2, 0)}, {"x": (3, 0)}, {"x": (5, 0)}]
