"""ข้อ 23 — the hands' angles: 05:25 gives 12.5°, 07:35 gives 17.5°, 16:20 gives 10° and 18:30 gives 15°; the smallest is 16:20.

The answer is the time. The kku23631_math solver with this paper's times."""

from otk.sheets.kku23631_math.q13 import check, solve  # noqa: F401

PARAMS = {'times': ('05.25', '07.35', '16.20', '18.30')}
ANSWER = "16.20"
VARIANTS = [{'times': ('05.25', '07.35', '16.25', '18.30')}, {'times': ('01.05', '03.15', '05.30', '10.55')}, {'times': ('12.00', '07.35', '16.20', '18.30')}]
