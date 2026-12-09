"""ข้อ 3 — as MWIT 2567 round 1 (8353), solved there: doughnuts are 30% of 7600 baht = 2280 baht for 120 pieces, 19 baht each (option 3)."""

from otk.sheets.mwit8353_math.q12 import check, solve  # noqa: F401

PARAMS = {'pct': 30, 'total': 7600, 'n': 120}
ANSWER = 19
VARIANTS = [{'n': 76}, {'pct': 35, 'total': 6000, 'n': 100}, {'total': 4000, 'n': 60}]
