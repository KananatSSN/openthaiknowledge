"""ข้อ 17.1 — 5 + √−6 in Z[√−6]: N = 25 + 6 = 31 is prime, so it is irreducible (ssru72746 ข้อ 16.2 with d = 6)."""

from otk.sheets.ssru72746_math.q23 import NOTE, check, solve  # noqa: F401

PARAMS = {"x": (5, 1), "d": 6}
ANSWER = "irreducible"
VARIANTS = [{"x": (2, 0)}, {"x": (6, 0)}, {"x": (10, 0)}]
