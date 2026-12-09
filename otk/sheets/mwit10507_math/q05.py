"""ข้อ 5 — as MWIT 2567 round 1 (8353), solved there: 40 heights 166…174 with counts 4, 4, 9, 3, 5, 2, 5, 8: the 20th is 169 and the 21st 171, median 170 (option 3)."""

from otk.sheets.mwit8353_math.q05 import check, solve  # noqa: F401

PARAMS = {'h': (166, 167, 168, 169, 171, 172, 173, 174), 'f': (4, 4, 9, 3, 5, 2, 5, 8)}
ANSWER = 170.0
VARIANTS = [{'f': (1, 1, 1, 1, 1, 1, 1, 1)}, {'f': (4, 4, 9, 4, 5, 2, 5, 8)}, {'f': (10, 1, 1, 1, 1, 1, 1, 1)}]
