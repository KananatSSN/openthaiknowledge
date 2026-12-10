"""ข้อ 4 — as MWIT 2567 round 1 (8353), solved there: heading north, turn 15° anticlockwise (345°), then 150° clockwise (135°, south-east): to head south (180°) turn 45° clockwise
(option 3). The leg lengths do not matter."""

from otk.sheets.mwit8353_math.q04 import check, solve  # noqa: F401

PARAMS = {'turns': (-15, 150), 'target': 180}
ANSWER = 45
VARIANTS = [{'turns': (-15, 120)}, {'turns': (30, 60), 'target': 0}, {'turns': (-90,), 'target': 0}]
