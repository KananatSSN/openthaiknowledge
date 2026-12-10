"""ข้อ 20 — as in the 8354 recollection of the same paper: two November sheets cut into dice nets: faces 6, 13, 14, 15, 16, 20 and 13, 17, 18, 19, 20, 24; a total above 33 in 15 of 36
throws, 5/12, so a + b = 17 (the operator written as a dot is read as +). Solved as 8519 item 19."""

from otk.sheets.mwit8354_math.q13 import check, solve  # noqa: F401

PARAMS = {'d1': (6, 13, 14, 15, 16, 20), 'd2': (13, 17, 18, 19, 20, 24), 't': 33}
ANSWER = 17
VARIANTS = [{'t': 30}, {'t': 40}, {'d1': (6, 13, 14, 15, 16, 12)}]
