"""ข้อ 15 — as the 2 ธ.ค. 66 paper (31202), solved there: of 2400 rai, townhouses 600, houses 900, park 120 and stadium 60, so offices 720."""

from otk.sheets.samsen31202_math.q15 import check, solve  # noqa: F401

PARAMS = {'total': 2400, 'town_deg': 90, 'ratio': (2, 3), 'stadium': (5, 2), 'park_deg': 18}
ANSWER = 720
VARIANTS = [{'total': 1200}, {'ratio': (1, 2)}, {'park_deg': 36}]
