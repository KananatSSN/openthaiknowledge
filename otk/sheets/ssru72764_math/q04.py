"""ข้อ 4 — lim (2n² + 4)/(6n² + 7) = 2/6 = 1/3 (ssru72761 ข้อ 4)."""

from otk.sheets.ssru72761_math.q04 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (2, 0, 4), "den": (6, 0, 7)}
ANSWER = 1 / 3
VARIANTS = [{"num": (1, 0, 0)}, {"num": (5, 1)}, {"den": (3, -7, 1)}]
NOTE = "A proof by definition; recorded as the limit."
