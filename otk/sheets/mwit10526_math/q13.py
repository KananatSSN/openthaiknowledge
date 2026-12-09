"""ข้อ 15 — the 8352 solver with T = 27.0, legs = 10.0 (this printed copy's values); answer 64.0."""

from otk.sheets.mwit8352_math.q15 import check, solve  # noqa: F401

PARAMS = {'T': 27.0, 'legs': 10.0, 'm': 2.0}
ANSWER = 64.0
VARIANTS = [{'T': 12.0}, {'legs': 16.0}, {'m': 3.0}]
TOL = 1e-09
