"""ข้อ 12 — as the 2 ธ.ค. 66 paper (31202), solved there (its item 13): the C shape is 8.5 wide, 8 tall and 3 deep with a 2.5 wall; the hidden back (26), left side (24), bottom (25.5) and underside of the top plate (18) total 93.5. Lengths are in half units."""

from otk.sheets.samsen31202_math.q13 import check, solve  # noqa: F401

PARAMS = {'w': 17, 'h': 16, 't': 1, 'wall': 5, 'd': 6}
ANSWER = 93.5
VARIANTS = [{'d': 8}, {'wall': 7}, {'h': 14, 't': 2}]
