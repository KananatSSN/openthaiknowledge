"""ข้อ 26 — as MWIT 2567 round 1 (8353), solved there: square of side s = 16 with A, D on a circle that touches BC: the centre is r from BC on the middle line, so (s − r)² + (s/2)² = r²,
r = 5s/8 = 10 (option 2)."""

from otk.sheets.mwit8353_math.q08 import check, solve  # noqa: F401

PARAMS = {'s': 16.0}
ANSWER = 10.0
VARIANTS = [{'s': 8.0}, {'s': 24.0}, {'s': 1.0}]
TOL = 1e-09
