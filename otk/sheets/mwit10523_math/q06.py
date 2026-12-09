"""ข้อ 6 — as in the 8354 recollection of the same paper: a cylinder of diameter 1 cm and height 7/π cm holds π(1/2)²(7/π) = 1.75 cm³; leaking 0.05 cm³ an hour, it empties in 35 hours."""

from otk.sheets.mwit8354_math.q10 import check, solve  # noqa: F401

PARAMS = {'d': 1.0, 'hpi': 7.0, 'rate': 0.05}
ANSWER = 35.0
VARIANTS = [{'d': 2.0}, {'hpi': 3.0}, {'rate': 0.25}]
TOL = 1e-06
