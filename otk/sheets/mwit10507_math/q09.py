"""ข้อ 14 — as MWIT 2567 round 1 (8353), solved there: shape n is an L of n squares, a column of ⌈(n + 1)/2⌉ over a row, coloured alternately with the corner always white (as in shapes
1-7); shape 77 has its 39 column squares from the top S, W, …, ending white, so 19 shaded there and 19 in the 38 squares of the row: 38
(option 4)."""

from otk.sheets.mwit8353_math.q14 import check, solve  # noqa: F401

PARAMS = {'n': 77}
ANSWER = 38
VARIANTS = [{'n': 7}, {'n': 6}, {'n': 100}]
