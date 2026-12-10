"""ข้อ 24 — r = cos 3x + x sin 3x: ±3i are not roots, y_p = (A + Bx)sin 3x + (C + Dx)cos 3x → (0, 1) (the family of sut73112_math.q09; its solve and check)."""

import math  # noqa: F401

from otk.sheets.sut73112_math.q09 import check, solve  # noqa: F401

PARAMS = {"p": -2.0, "q": -2.0, "r": 3j, "n": 1}
ANSWER = (0, 1)
VARIANTS = [{"n": 0}, {"r": 1j}, {"p": 0.0, "q": 9.0}]
