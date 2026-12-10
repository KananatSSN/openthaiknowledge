"""ข้อ 32 — as MWIT 2567 round 1 (8353), solved there: X = 256³ RGB colours and Y = 16⁶ HEX colours, X + Y = 33,554,432; its thousands, hundreds, tens and units digits are 4, 4, 3, 2:
sum 13."""

from otk.sheets.mwit8353_math.q24 import check, solve  # noqa: F401

PARAMS = {'levels': 256, 'channels': 3}
ANSWER = 13
VARIANTS = [{'channels': 2}, {'levels': 16}, {'levels': 4096}]
