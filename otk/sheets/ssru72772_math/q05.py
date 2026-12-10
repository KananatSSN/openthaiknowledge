"""ข้อ 5 — lim (n² + 1)/(n² − 1) = 1 (ssru72761 ข้อ 4)."""

from otk.sheets.ssru72761_math.q04 import TOL, check, solve  # noqa: F401

PARAMS = {"num": (1, 0, 1), "den": (1, 0, -1)}
ANSWER = 1.0
VARIANTS = [{"num": (1, 0, 0, 0)}, {"num": (5, 1)}, {"den": (3, -7, 1)}]
NOTE = "A proof by definition; recorded as the limit."
