"""ข้อ 22 — as the 2 ธ.ค. 66 paper (31202), solved there: 0.075 m³ takes 30 kg, so 2.4 m³ takes 960 kg: 16 bags of 60 kg."""

from otk.sheets.samsen31202_math.q22 import check, solve  # noqa: F401

PARAMS = {'slab': (5, 75, 200), 'kg': 30, 'walk': (200, 1500, 8), 'bag': 60}
ANSWER = 16
VARIANTS = [{'bag': 50}, {'walk': (200, 1500, 5)}, {'kg': 25}]
