"""ข้อ 5 — f = 1 on (0, 2) and 0 at 0, 1, 2: integrable on [0, 2] with ∫ f = 2 (finitely many points do not matter) (ssru72762 ข้อ 5)."""

from otk.sheets.ssru72762_math.q07 import TOL, check, solve  # noqa: F401

PARAMS = {"v": (1.0, 1.0, 0.0)}
ANSWER = 2.0
VARIANTS = [{"v": (0.0, 5.0, -1.0)}, {"v": (2.0, 1.0, 7.0)}, {"v": (-1.0, 4.0, 4.0)}]
NOTE = ("A 'show that' item; recorded as the value of the integral. v = (value on (0, 1), on (1, 2), at 1); the zero values at the "
        "end points 0 and 2 change no Darboux sum in the limit.")
