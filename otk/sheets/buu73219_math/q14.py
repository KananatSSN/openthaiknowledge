"""ข้อ 14 — f′(0) of |x| by the definition: |h|/h is 1 for h > 0 and −1 for h < 0, so f′(0) does not exist.

The answer is ("DNE", −1, 1) (buu73218 ข้อ 11 with a = 0).
"""

from otk.sheets.buu73218_math.q11 import TOL, check, solve  # noqa: F401

PARAMS = {"a": 0.0}
ANSWER = ("DNE", -1.0, 1.0)
VARIANTS = [{"a": 3.0}, {"a": -2.0}, {"a": 7.5}]
