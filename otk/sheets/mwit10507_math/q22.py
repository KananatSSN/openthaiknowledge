"""ข้อ 27 — as MWIT 2567 round 1 (8353), solved there: two parallels cut by two lines meeting at a right angle between them; the second line makes 121° with the lower parallel, so the
first makes 121° − 90° = 31° with the upper one (option 1)."""

from otk.sheets.mwit8353_math.q09 import check, solve  # noqa: F401

PARAMS = {'given': 121.0}
ANSWER = 31.0
VARIANTS = [{'given': 130.0}, {'given': 100.0}, {'given': 145.0}]
TOL = 1e-09
