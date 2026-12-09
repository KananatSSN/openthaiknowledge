"""ข้อ 2 — as in the 8519 recollection of the same paper: z = 1728, y = ∛z = 12, x = √y = 2√3: √3·x + 2y = 6 + 24 = 30."""

from otk.sheets.mwit8519_math.q02 import check, solve  # noqa: F401

PARAMS = {'z': 1728}
ANSWER = 30.0
VARIANTS = [{'z': 27}, {'z': 8}, {'z': 216}]
TOL = 1e-09
