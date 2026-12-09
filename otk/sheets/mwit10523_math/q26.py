"""ข้อ 26 — the 8354 solver with bits = 7 (this copy's reading); answer 84.0."""

from otk.sheets.mwit8354_math.q26 import check, solve  # noqa: F401

PARAMS = {'n': 128, 'bits': 7}
ANSWER = 84.0
VARIANTS = [{'bits': 8}, {'n': 64}, {'n': 32}]
