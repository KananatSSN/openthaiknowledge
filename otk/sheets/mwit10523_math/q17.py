"""ข้อ 17 — as in the 8519 recollection of the same paper: a sum of squares is 0 only if each is: x + y = 4, x + z = 1, x − z = −1, so x = 0, z = 1, y = 4 and x² + y² − z² = 15."""

from otk.sheets.mwit8519_math.q17 import check, solve  # noqa: F401

PARAMS = {'c': (4, 1, -1)}
ANSWER = 15
VARIANTS = [{'c': (0, 0, 0)}, {'c': (5, 3, 1)}, {'c': (2, 4, 2)}]
