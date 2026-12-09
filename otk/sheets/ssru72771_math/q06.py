"""ข้อ 6 — f = 0 on [−1, 0) and 1 on [0, 1] is integrable on [−1, 1] with ∫ f = 1 (one jump; U − L ≤ ‖P‖). Shifted by 1 this is
ssru72762 ข้อ 5 on [0, 2] with values (0, 1) and 1 at the jump."""

from otk.sheets.ssru72762_math.q07 import TOL, check, solve  # noqa: F401

PARAMS = {"v": (0.0, 1.0, 1.0)}
ANSWER = 1.0
VARIANTS = [{"v": (0.0, 5.0, -1.0)}, {"v": (2.0, 1.0, 7.0)}, {"v": (-1.0, 4.0, 4.0)}]
NOTE = "A 'show that' item; recorded as the value of the integral. v = (value left of the jump, right of it, at it)."
