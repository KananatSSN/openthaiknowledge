"""ข้อ 1 — as MWIT 2567 round 1 (8353), solved there: shop A: 120 less 15% = 102 baht; shop B: 140 less 25% = 105 baht; the cheaper is shop A at 102 (option 2)."""

from otk.sheets.mwit8353_math.q13 import check, solve  # noqa: F401

PARAMS = {'A': (120, 15), 'B': (140, 25)}
ANSWER = ('A', 102.0)
VARIANTS = [{'B': (140, 30)}, {'A': (100, 0)}, {'A': (200, 50), 'B': (150, 20)}]
