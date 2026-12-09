"""ข้อ 2 — as MWIT 2567 round 1 (8353), solved there: regular hexagon of side 4; the midpoints of alternate sides are 6 apart (apothem 2√3 times √3), so the triangle is (√3/4)·36 = 9√3
(option 5)."""

from otk.sheets.mwit8353_math.q07 import check, solve  # noqa: F401

PARAMS = {'s': 4.0}
ANSWER = 15.58845726811989
VARIANTS = [{'s': 2.0}, {'s': 6.0}, {'s': 1.0}]
TOL = 1e-09
