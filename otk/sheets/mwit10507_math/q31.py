"""ข้อ 36 — as MWIT 2567 round 1 (8353), solved there: purple rgb(255, 0, 255) is hsl(300°, 100%, 50%) by the page's formulas: h − 3s + l = 300 − 300 + 50 = 50."""

from otk.sheets.mwit8353_math.q28 import check, solve  # noqa: F401

PARAMS = {'rgb': (255, 0, 255)}
ANSWER = 50.0
VARIANTS = [{'rgb': (255, 0, 0)}, {'rgb': (0, 255, 255)}, {'rgb': (128, 128, 0)}]
TOL = 1e-06
