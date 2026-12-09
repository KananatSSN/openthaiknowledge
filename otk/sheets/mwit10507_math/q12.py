"""ข้อ 17 — as MWIT 2567 round 1 (8353), solved there: the elder leaves at 8:00 at 24 km/h, the younger at 8:06 at 30 km/h: the 2.4 km lead closes at 6 km/h in 0.4 h, so the younger rides
12 km."""

from otk.sheets.mwit8353_math.q20 import check, solve  # noqa: F401

PARAMS = {'v1': 24, 'v2': 30, 'lag': 6}
ANSWER = 12.0
VARIANTS = [{'lag': 10}, {'v2': 40}, {'v1': 12, 'v2': 18, 'lag': 15}]
TOL = 1e-06
