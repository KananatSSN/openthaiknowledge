"""ข้อ 23 — as in the 8354 recollection of the same paper: M, W, I, T in 8-bit ASCII are 01001101, 01010111, 01001001, 01010100: 4 + 5 + 3 + 3 = 15 ones."""

from otk.sheets.mwit8354_math.q23 import check, solve  # noqa: F401

PARAMS = {'word': 'MWIT'}
ANSWER = 15
VARIANTS = [{'word': 'A'}, {'word': 'KVIS'}, {'word': 'mwit'}]
